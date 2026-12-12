"""Run the full pipeline: python main.py"""
from src.load_data import load_events, find_loser
from src.turning_point import find_turning_point, match_summary
from src.tactical_advisor import build_report, validate_report, save_report

NEXT_OPPONENT = {
    "name": "City Athletic",
    "style": "high press, wide overloads",
    "strengths": ["fast wingers"],
    "weaknesses": ["space behind full-backs", "slow centre-back pairing"],
}


def main(path="data/sample/match_events.csv", visuals=False):
    df = load_events(path)
    result = find_loser(df)
    if result is None:
        print("Draw - nothing to analyse.")
        return
    loser, winner = result
    tp = find_turning_point(df, loser, winner)
    summary = match_summary(df, loser, winner)
    report = build_report(summary, tp, NEXT_OPPONENT)
    validate_report(report)
    save_report(report)
    print(f"{loser} lost to {winner}. Turning point: minutes {tp['window']}")
    print("Report saved to data/processed/report.md")
    if visuals:
        from src.visuals import plot_turning_point
        print("Chart:", plot_turning_point(df, tp["window"]))


if __name__ == "__main__":
    import sys
    main(visuals="--visuals" in sys.argv)
