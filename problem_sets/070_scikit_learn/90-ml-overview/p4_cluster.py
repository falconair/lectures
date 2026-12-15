"""
PROBLEM 4
Practises: scaling the columns before clustering, so that no column decides the result by its size.

Task: fill in the function cluster_stocks.

To check your work, type:
    python p4_cluster.py

It should print, for each of the 3 clusters that cluster_stocks made, how many
stocks it holds and the median of five of their columns, largest cluster first.
Yours may differ in the last digit:
             stocks    vol   beta  avg_dollar_vol  last_price  total_ret
    cluster
    1           290  0.012  0.191       403578871      139.52      0.010
    2           119  0.021  0.595       310312802      126.68     -0.026
    0            59  0.026  0.189       505210940      137.64      0.167
"""

from pathlib import Path

import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# features.csv sits in the same folder as this file, wherever you run it from
FEATURES_FILE = Path(__file__).parent / "features.csv"

# the columns a model may learn from
FEATURES = ["mean_ret", "vol", "total_ret", "avg_range", "max_abs_move", "avg_dollar_vol", "last_price", "beta"]


def load_features() -> pd.DataFrame:
    """Return one row per stock, with the ticker as the index: the FEATURES columns, market_cap and is_outlier."""
    return pd.read_csv(FEATURES_FILE, index_col="ticker")


def cluster_stocks(features_df: pd.DataFrame, n_clusters: int) -> pd.Series:
    """Put each stock in one of n_clusters groups of similar stocks.

    First scale every column of features_df with StandardScaler: avg_dollar_vol
    is in the billions and vol is around 0.02, and unscaled the clusters would
    depend on avg_dollar_vol alone. Then cluster the scaled columns with
    KMeans(n_clusters=n_clusters, random_state=0, n_init=10).

    Args:
        features_df: one row per stock, with only the columns to cluster on.
        n_clusters: how many clusters to make.

    Returns:
        A Series with the same index as features_df: each stock's cluster,
        a whole number from 0 to n_clusters - 1.

    Example:
        features_df = pd.DataFrame({"vol": [0.01, 0.01, 0.01, 0.03, 0.03, 0.03],
                                    "avg_dollar_vol": [1e9, 2e9, 4e9, 1e9, 2e9, 4e9]})
        cluster_stocks(features_df, 2)
    returns
        0    0
        1    0
        2    0
        3    1
        4    1
        5    1
        dtype: int32
    The three calm stocks are one cluster and the three volatile ones the
    other. Unscaled, the third and sixth stocks (4e9 dollars a day) would be
    a cluster of their own.
    """
    raise NotImplementedError  # YOUR WORK: replace this line


# ---- do not change anything below this line --------------------------------
if __name__ == "__main__":
    features_df = load_features()
    features_df = features_df[~features_df["is_outlier"]]  # leave out the 25 most unusual stocks, as the lecture does
    clusters = cluster_stocks(features_df[FEATURES], 3)
    profile_df = features_df.groupby(clusters.rename("cluster")).agg(
        stocks=("vol", "size"),
        vol=("vol", "median"),
        beta=("beta", "median"),
        avg_dollar_vol=("avg_dollar_vol", "median"),
        last_price=("last_price", "median"),
        total_ret=("total_ret", "median"),
    )
    profile_df["avg_dollar_vol"] = profile_df["avg_dollar_vol"].round().astype("int64")
    print(profile_df.sort_values("stocks", ascending=False).round(3).to_string())
