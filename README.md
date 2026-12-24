# AI Traffic Prediction and Route Optimization

Flask + scikit-learn Random Forest + NetworkX Dijkstra + Leaflet.

## Requirements
- Python 3.10+
- Internet access for Leaflet JS/CSS and OpenStreetMap background tiles

## Install and run

Windows PowerShell:
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python generate_dataset.py
python train_model.py
python app.py
```
If PowerShell activation is blocked, use `.venv\Scripts\python.exe` instead of `python` for each command.

macOS/Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python generate_dataset.py
python train_model.py
python app.py
```

Open http://127.0.0.1:5000

## Example API
```bash
curl -X POST http://127.0.0.1:5000/api/route -H "Content-Type: application/json" -d '{"source":"A","destination":"H","hour":8,"day_of_week":0,"rain":1}'
```

## Workflow
1. `road_network.py` defines a fictional road graph (nodes A-H).
2. `generate_dataset.py` simulates 12,000 travel-time observations.
3. `train_model.py` fits a Random Forest and saves metrics + model.
4. `routing.py` predicts every edge's travel time for the chosen scenario, then runs Dijkstra.
5. `app.py` serves the HTML page and route API.
6. The Leaflet frontend draws colored edges and the selected route.

## Academic limitations
- Dataset is synthetic and generated from a rule-based simulation; good test scores do NOT establish real-world forecasting accuracy.
- Road network is fictional, coordinates are for display only, and segments are straight map lines rather than real streets.
- Travel time uses a departure-hour snapshot rather than changing dynamically during the journey.
- A shortest-distance route is used as baseline; it may equal the fastest route.
- Weather is a binary rain flag. There is no live traffic feed.
- Do not use this project for real-world navigation.

## Evaluation
`models/metrics.json` stores MAE (minutes), RMSE (minutes), R² and dataset sizes. Train/test split is random on synthetic records, not a future-time holdout.

## Suggested improvements
Use a real road graph from OSMnx, collect historical road-segment speeds, hold out future time periods for testing, and add a live traffic source where legally and technically available.
