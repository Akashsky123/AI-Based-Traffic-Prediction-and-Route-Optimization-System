"""Generate reproducible SYNTHETIC segment-level travel time training data."""
from pathlib import Path
import numpy as np
import pandas as pd
from road_network import build_graph

DATA_PATH = Path(__file__).resolve().parent / 'data' / 'traffic_data.csv'

def generate(n=12000, seed=42):
    rng = np.random.default_rng(seed)
    edges = list(build_graph().edges(data=True))
    records = []
    for _ in range(n):
        u, v, road = edges[int(rng.integers(len(edges)))]
        hour = int(rng.integers(0,24))
        day = int(rng.integers(0,7))  # Monday=0
        rain = int(rng.random() < 0.22)
        peak = int((7 <= hour <= 10) or (17 <= hour <= 20))
        weekend = int(day >= 5)
        base = road['distance_km'] / road['speed_limit'] * 60
        # Synthetic delay model: peak traffic, rain, lower road capacity, and random noise
        factor = 1.0 + peak * (0.75 if not weekend else 0.25) + rain * 0.32
        factor += (60-road['speed_limit'])/100 + (0.15 if 11 <= hour <= 16 else 0)
        factor += rng.normal(0, 0.09)
        travel_time = max(base * 0.8, base * factor)
        records.append({
            'distance_km': road['distance_km'], 'speed_limit': road['speed_limit'],
            'hour': hour, 'day_of_week': day, 'rain': rain,
            'travel_time_min': round(float(travel_time), 3)
        })
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(records).to_csv(DATA_PATH,index=False)
    print(f'Generated {n} synthetic records at {DATA_PATH}')

if __name__ == '__main__':
    generate()
