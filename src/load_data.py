"""Load and validate match events.

Expected columns: minute, team, event, xg, zone
"""
import pandas as pd

REQUIRED = ["minute", "team", "event", "xg", "zone"]


def load_events(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")
    df["minute"] = pd.to_numeric(df["minute"], errors="raise")
    df["xg"] = pd.to_numeric(df["xg"], errors="raise").fillna(0.0)
    return df.sort_values("minute").reset_index(drop=True)


def final_score(df: pd.DataFrame) -> dict:
    goals = df[df["event"] == "goal"].groupby("team").size()
    return {team: int(goals.get(team, 0)) for team in df["team"].unique()}


def find_loser(df: pd.DataFrame):
    """Return (loser, winner) or None for a draw."""
    score = final_score(df)
    teams = sorted(score, key=score.get)
    if len(teams) < 2 or score[teams[0]] == score[teams[-1]]:
        return None
    return teams[0], teams[-1]
