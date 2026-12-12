"""Detect when momentum shifted against the losing team.

Idea: slide a window over the match. In each window compute
  xG difference = opponent xG - loser xG
The window with the largest positive swing (vs. the previous window)
is the turning point.
"""
import pandas as pd


def rolling_xg(df: pd.DataFrame, team: str, window: int = 15, step: int = 5) -> pd.DataFrame:
    """xG for `team` in each [start, start+window) slice of the match."""
    end_minute = int(df["minute"].max()) + 1
    rows = []
    for start in range(0, max(end_minute - window + 1, 1), step):
        chunk = df[(df["minute"] >= start) & (df["minute"] < start + window)]
        rows.append({
            "start": start,
            "end": start + window,
            "xg": round(chunk.loc[chunk["team"] == team, "xg"].sum(), 3),
        })
    return pd.DataFrame(rows)


def find_turning_point(df: pd.DataFrame, loser: str, winner: str,
                       window: int = 15, step: int = 5) -> dict:
    loser_xg = rolling_xg(df, loser, window, step)
    winner_xg = rolling_xg(df, winner, window, step)
    diff = (winner_xg["xg"] - loser_xg["xg"]).rename("diff")
    swing = diff.diff().fillna(0.0)          # change in dominance window-to-window

    idx = int(swing.idxmax())
    start, end = int(loser_xg.loc[idx, "start"]), int(loser_xg.loc[idx, "end"])
    chunk = df[(df["minute"] >= start) & (df["minute"] < end)]

    return {
        "window": (start, end),
        "swing": round(float(swing.iloc[idx]), 3),
        "winner_xg_in_window": round(float(winner_xg.loc[idx, "xg"]), 3),
        "loser_xg_in_window": round(float(loser_xg.loc[idx, "xg"]), 3),
        "winner_shots_in_window": int(((chunk["team"] == winner) & chunk["event"].isin(["shot", "goal"])).sum()),
        "loser_turnovers_def_third": int(((chunk["team"] == loser) & (chunk["event"] == "turnover")
                                          & (chunk["zone"] == "def_third")).sum()),
    }


def match_summary(df: pd.DataFrame, loser: str, winner: str) -> dict:
    def total(team, col_filter=None):
        sub = df[df["team"] == team]
        return sub
    out = {}
    for label, team in (("loser", loser), ("winner", winner)):
        sub = df[df["team"] == team]
        out[label] = {
            "team": team,
            "xg": round(float(sub["xg"].sum()), 2),
            "shots": int(sub["event"].isin(["shot", "goal"]).sum()),
            "goals": int((sub["event"] == "goal").sum()),
            "turnovers_def_third": int(((sub["event"] == "turnover") & (sub["zone"] == "def_third")).sum()),
        }
    return out
