"""Turn metrics into a tactical report (rule-based, with schema validation).

Week 3 upgrade: replace/augment build_report() with an LLM call, then
run validate_report() on the output so you never trust text blindly.
"""
import json
from pathlib import Path

REQUIRED_KEYS = {"match", "turning_point", "reasons_lost", "improvements", "next_opponent_plan"}


def build_report(summary: dict, tp: dict, next_opponent: dict) -> dict:
    loser, winner = summary["loser"], summary["winner"]
    reasons, fixes = [], []

    if tp["loser_turnovers_def_third"] >= 2:
        reasons.append(f"{tp['loser_turnovers_def_third']} turnovers in own defensive third during minutes "
                       f"{tp['window'][0]}-{tp['window'][1]} gave {winner['team']} high-quality chances.")
        fixes.append("Play safer exits under pressure: add a goalkeeper/outlet option and clear when pressed.")
    if winner["xg"] > loser["xg"] * 1.5:
        reasons.append(f"{winner['team']} created far better chances (xG {winner['xg']} vs {loser['xg']}).")
        fixes.append("Compact the block and protect the box; force shots from outside the area.")
    if loser["shots"] < winner["shots"]:
        reasons.append("Too little attacking output to stay in the game.")
        fixes.append("Keep a counter-attacking outlet so the opponent cannot commit everyone forward.")
    if not reasons:
        reasons.append("No single dominant cause found; margins were small.")

    plan = [f"Opponent style: {next_opponent.get('style', 'unknown')}."]
    for weakness in next_opponent.get("weaknesses", []):
        plan.append(f"Exploit: {weakness}.")
    for strength in next_opponent.get("strengths", []):
        plan.append(f"Neutralise: {strength}.")

    return {
        "match": {"loser": loser["team"], "winner": winner["team"]},
        "turning_point": tp,
        "reasons_lost": reasons,
        "improvements": fixes,
        "next_opponent_plan": plan,
    }


def validate_report(report: dict) -> None:
    missing = REQUIRED_KEYS - set(report)
    if missing:
        raise ValueError(f"Report missing keys: {missing}")
    start, end = report["turning_point"]["window"]
    if not (0 <= start < end <= 130):
        raise ValueError("Turning-point window is outside a normal match length")
    for key in ("reasons_lost", "improvements", "next_opponent_plan"):
        if not report[key]:
            raise ValueError(f"'{key}' is empty")


def save_report(report: dict, out_dir: str = "data/processed") -> None:
    Path(out_dir).mkdir(parents=True, exist_ok=True)
    Path(out_dir, "report.json").write_text(json.dumps(report, indent=2))
    md = [f"# Tactical Report: {report['match']['loser']} vs {report['match']['winner']}\n",
          f"**Turning point:** minutes {report['turning_point']['window'][0]}-"
          f"{report['turning_point']['window'][1]}\n",
          "## Why they lost", *[f"- {r}" for r in report["reasons_lost"]],
          "\n## What to improve", *[f"- {r}" for r in report["improvements"]],
          "\n## Next opponent plan", *[f"- {r}" for r in report["next_opponent_plan"]]]
    Path(out_dir, "report.md").write_text("\n".join(md))
