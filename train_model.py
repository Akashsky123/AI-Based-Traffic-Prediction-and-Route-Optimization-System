"""Train traffic travel-time regressor and persist metrics."""
from pathlib import Path
import json
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

ROOT = Path(__file__).resolve().parent
FEATURES = ['distance_km','speed_limit','hour','day_of_week','rain']

def train():
    path = ROOT / 'data' / 'traffic_data.csv'
    if not path.exists():
        raise FileNotFoundError('Run python generate_dataset.py first')
    df = pd.read_csv(path)
    x = df[FEATURES]
    y = df['travel_time_min']
    x_train, x_test, y_train, y_test = train_test_split(x,y,test_size=0.2,random_state=42)
    model = RandomForestRegressor(n_estimators=120, min_samples_leaf=3, random_state=42, n_jobs=-1)
    model.fit(x_train,y_train)
    pred = model.predict(x_test)
    metrics = {
        'mae_minutes': round(float(mean_absolute_error(y_test,pred)),3),
        'rmse_minutes': round(float(mean_squared_error(y_test,pred)**0.5),3),
        'r2': round(float(r2_score(y_test,pred)),4),
        'training_rows': int(len(x_train)), 'test_rows': int(len(x_test)),
        'dataset': 'synthetic; not real-world traffic'
    }
    (ROOT/'models').mkdir(exist_ok=True)
    joblib.dump(model, ROOT/'models'/'traffic_model.joblib')
    (ROOT/'models'/'metrics.json').write_text(json.dumps(metrics,indent=2))
    print(json.dumps(metrics,indent=2))

if __name__ == '__main__':
    train()
