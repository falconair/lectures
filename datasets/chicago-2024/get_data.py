"""Download the Chicago data that goes with the taxi trips (datasets/taxi-trips/).

Run it from this folder:  python get_data.py          (everything except Divvy)
                          python get_data.py --divvy  (also Divvy's bike trips; see howtoget.md)

It uses only the standard library. Every file is written here, gzipped.
The daily tables cover 2001-2025; the large tables cover the taxi trips'
months, January and February 2024. Change the dates below for other periods.
"""
import argparse
import csv
import gzip
import io
import json
import pathlib
import urllib.parse
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
PORTAL = "https://data.cityofchicago.org/resource"
NOAA = "https://www.ncei.noaa.gov/access/services/data/v1"
DAILY = ("2001-01-01", "2025-12-31")
TAXI_MONTHS = ("2024-01-01", "2024-02-29")
PAGE = 50_000


def get(url):
    request = urllib.request.Request(url, headers={"User-Agent": "course-data-download"})
    with urllib.request.urlopen(request, timeout=600) as response:
        return response.read()


def soda(dataset, **params):
    """One request to the City's data portal (Socrata). Returns CSV text."""
    query = urllib.parse.urlencode({f"${k}": v for k, v in params.items()})
    return get(f"{PORTAL}/{dataset}.csv?{query}").decode("utf-8")


def between(column, first, last):
    return f"{column} between '{first}T00:00:00' and '{last}T23:59:59'"


def save(name, text):
    path = HERE / name
    with gzip.open(path, "wt", encoding="utf-8", newline="") as f:
        f.write(text)
    rows = sum(1 for _ in csv.reader(io.StringIO(text))) - 1
    print(f"{name}: {rows:,} rows, {path.stat().st_size / 1e6:.1f} MB")


def all_rows(dataset, where, order=":id"):
    """Every row matching `where`, fetched a page at a time."""
    header, body, offset = None, [], 0
    while True:
        page = soda(dataset, where=where, order=order, limit=PAGE, offset=offset)
        first, _, rest = page.partition("\n")
        header = header or first
        if not rest.strip():
            break
        body.append(rest if rest.endswith("\n") else rest + "\n")
        offset += PAGE
    return header + "\n" + "".join(body)


def weather():
    """Daily weather at O'Hare (NOAA station USW00094846), in °F, inches and mph."""
    params = {"dataset": "daily-summaries", "stations": "USW00094846",
              "startDate": DAILY[0], "endDate": DAILY[1],
              "dataTypes": "TMAX,TMIN,PRCP,SNOW,SNWD,AWND", "units": "standard", "format": "csv"}
    save("weather_ohare_daily.csv.gz", get(f"{NOAA}?{urllib.parse.urlencode(params)}").decode("utf-8"))


def cta_daily():
    """CTA bus and rail boardings, whole system, one row per day."""
    save("cta_ridership_daily.csv.gz", all_rows("6iiy-9s97", between("service_date", *DAILY), "service_date"))


def cta_stations():
    """Entries at each 'L' station, one row per station per day."""
    save("cta_l_station_entries_2024-01_02.csv.gz",
         all_rows("5neh-572f", between("date", *TAXI_MONTHS), "date, station_id"))


def community_areas():
    """Chicago's 77 community areas: number and name (CSV), and outlines (GeoJSON)."""
    rows = json.loads(get(f"{PORTAL}/igwz-8jzy.json?$select=area_numbe,community&$limit=100"))
    rows.sort(key=lambda r: int(r["area_numbe"]))
    text = "area,name\n" + "".join(f'{r["area_numbe"]},{r["community"].title()}\n' for r in rows)
    save("community_areas.csv.gz", text)
    geo = get(f"{PORTAL}/igwz-8jzy.geojson")
    with gzip.open(HERE / "community_areas.geojson.gz", "wb") as f:
        f.write(geo)
    print(f"community_areas.geojson.gz: {(HERE / 'community_areas.geojson.gz').stat().st_size / 1e6:.1f} MB")


def crimes():
    save("crimes_2024-01_02.csv.gz", all_rows("ijzp-q8t2", between("date", *TAXI_MONTHS)))


def crashes():
    save("traffic_crashes_2024-01_02.csv.gz", all_rows("85ca-t3if", between("crash_date", *TAXI_MONTHS)))


def service_requests():
    save("service_requests_311_2024-01_02.csv.gz", all_rows("v6vf-nfxy", between("created_date", *TAXI_MONTHS)))


def rideshare():
    """Uber, Lyft and other ride-hail trips, counted by the portal per day and pickup area.

    The full trip table has about 14 million rows for these two months, too big to keep.
    """
    select = ("date_trunc_ymd(trip_start_timestamp) as date, pickup_community_area, count(*) as trips, "
              "sum(trip_miles) as miles, sum(trip_seconds) as seconds, sum(fare) as fare, sum(tip) as tips, "
              "sum(additional_charges) as additional_charges, sum(trip_total) as total, "
              "sum(case(shared_trip_authorized, 1, true, 0)) as shared_authorized")
    months = [("2024-01-01", "2024-01-31"), ("2024-02-01", "2024-02-29")]  # one request per month
    header, body = None, []
    for first, last in months:
        page = soda("n26f-ihde", select=select, where=between("trip_start_timestamp", first, last),
                    group="date, pickup_community_area", order="date, pickup_community_area", limit=PAGE)
        top, _, rest = page.partition("\n")
        header = header or top
        body.append(rest if rest.endswith("\n") else rest + "\n")
    save("rideshare_daily_by_pickup_area_2024-01_02.csv.gz", header + "\n" + "".join(body))


def divvy():
    """Divvy's bike trips for the taxi months. Not kept in git: Divvy's license forbids
    publishing the data as a stand-alone dataset (see howtoget.md)."""
    for month in ("202401", "202402"):
        name = f"{month}-divvy-tripdata.zip"
        (HERE / name).write_bytes(get(f"https://divvy-tripdata.s3.amazonaws.com/{name}"))
        print(f"{name}: {(HERE / name).stat().st_size / 1e6:.1f} MB")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--divvy", action="store_true", help="also download Divvy's bike trips (kept out of git)")
    p.add_argument("--only", nargs="*", help="run only these, e.g. --only weather crimes")
    a = p.parse_args()
    steps = [weather, cta_daily, cta_stations, community_areas, crimes, crashes, service_requests, rideshare]
    if a.divvy:
        steps.append(divvy)
    for step in steps:
        if not a.only or step.__name__ in a.only:
            step()


if __name__ == "__main__":
    main()
