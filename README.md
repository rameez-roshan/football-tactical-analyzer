# Football Tactical Match Analyzer

Finds the turning point where the losing team lost control, explains why,
suggests fixes, and plans a counter for the next opponent. Week 4 adds pitch
visuals and a narrated video.

## Setup
```
python -m venv .venv
.venv\Scripts\activate        # Windows  (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
```

## Run
```
python main.py              # report -> data/processed/report.md / report.json
python main.py --visuals    # also saves outputs/charts/turning_point.png
pytest                      # run tests
```

## Architecture
| File | Job |
|---|---|
| `src/load_data.py` | Load CSV, validate columns, find loser/winner |
| `src/turning_point.py` | Rolling xG windows, find biggest momentum swing |
| `src/tactical_advisor.py` | Rules -> report, schema validation, save JSON/MD |
| `src/visuals.py` | Pitch chart of the turning-point window |
| `src/video_builder.py` | TTS narration + image -> mp4 |

## Roadmap
Week 1 Python/Git basics · Week 2 real data + pandas · Week 3 advisor/LLM + validation · Week 4 visuals + video.
