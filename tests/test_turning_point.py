import pandas as pd
from src.turning_point import find_turning_point, rolling_xg


def make_df():
    rows = [
        (5, "A", "shot", 0.1, "mid_third"),
        (10, "A", "shot", 0.1, "mid_third"),
        (22, "B", "shot", 0.4, "box"),
        (25, "B", "shot", 0.4, "box"),
        (27, "A", "turnover", 0.0, "def_third"),
        (28, "A", "turnover", 0.0, "def_third"),
        (29, "B", "goal", 0.5, "box"),
        (40, "B", "shot", 0.3, "box"),
    ]
    return pd.DataFrame(rows, columns=["minute", "team", "event", "xg", "zone"])


def test_rolling_xg_sums_window():
    df = make_df()
    r = rolling_xg(df, "B", window=15, step=5)
    first_20 = r[r["start"] == 20].iloc[0]
    assert abs(first_20["xg"] - 1.3) < 1e-9


def test_turning_point_found_around_minute_20():
    tp = find_turning_point(make_df(), loser="A", winner="B", window=15, step=5)
    assert tp["window"][0] <= 22 < tp["window"][1]
    assert tp["loser_turnovers_def_third"] >= 1
