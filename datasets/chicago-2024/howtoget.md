# Chicago, January–February 2024 (and 25 years of daily data)

Data that goes with the taxi trips in `../taxi-trips/` (January and February 2024), downloaded on 2026-11-16 with `get_data.py` in this folder (`python get_data.py`; standard library only). Every file is a gzipped CSV except the map outlines. About 21 MB in all.

| File | Rows | One row per | Source |
|---|---|---|---|
| `weather_ohare_daily.csv.gz` | 9,131 | day, 2001-01-01 to 2025-12-31: high and low (°F), rain and snowfall (inches), snow on the ground (inches), average wind (mph) | NOAA daily summaries, O'Hare station USW00094846 |
| `cta_ridership_daily.csv.gz` | 9,131 | day, 2001-01-01 to 2025-12-31: bus, rail and total boardings, and the CTA's day type (W weekday, A Saturday, U Sunday or holiday) | City of Chicago data portal, dataset `6iiy-9s97` |
| `cta_l_station_entries_2024-01_02.csv.gz` | 8,580 | 'L' station per day (143 stations) | portal, `5neh-572f` |
| `community_areas.csv.gz` | 77 | community area: number and name | portal, `igwz-8jzy` |
| `community_areas.geojson.gz` | 77 | community area outline, for maps | portal, `igwz-8jzy` |
| `crimes_2024-01_02.csv.gz` | 39,714 | reported crime (block-level address, type, arrest, community area) | portal, `ijzp-q8t2` |
| `traffic_crashes_2024-01_02.csv.gz` | 16,034 | traffic crash reported to the police | portal, `85ca-t3if` |
| `service_requests_311_2024-01_02.csv.gz` | 309,711 | request to 311 (potholes, noise, information calls, ...) | portal, `v6vf-nfxy` |
| `rideshare_daily_by_pickup_area_2024-01_02.csv.gz` | 4,680 | day and pickup community area (empty = outside Chicago): ride-hail trips (Uber, Lyft and others) counted and summed by the portal | portal, `n26f-ihde` |

Things worth knowing:

- The ride-hail data is counted by day and pickup area because the trip table itself has 14,156,328 rows for these two months (about 1 GB compressed). The counts add up to that total.
- The CTA marks some holidays as ordinary weekdays: Martin Luther King Day, 2024-01-15, is `W`.
- The weather is measured at O'Hare, not downtown.
- The portal's timestamps are Chicago local time.

**Divvy's bike trips are not here.** `python get_data.py --divvy` downloads January and February 2024 (two zips, about 14 MB) into this folder, and `.gitignore` keeps them out of git: Divvy's data license (divvybikes.com/data-license-agreement) forbids publishing the data "as a stand-alone dataset".

Terms: NOAA's data is in the public domain. The City of Chicago's data is published under the portal's terms of use (data.cityofchicago.org).
