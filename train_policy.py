import os
import json
import joblib
import numpy as np
from sklearn.ensemble import RandomForestRegressor

def calculate_threat_risk(x, y, threat_zones):
    risk = 0
    for zone in threat_zones:
        dist = np.sqrt((x - zone["x"])**2 + (y - zone["y"])**2)
        if dist <= zone["radius"]:
            risk += zone["danger_level"] * (zone["radius"] - dist + 1)
    return risk

def train_policy():
    with open("data/mission_config.json", "r", encoding="utf-8") as f:
        mission = json.load(f)

    threat_zones = mission["threat_zones"]

    # Training dataset for AI policy
    X = []
    y = []

    for _ in range(5000):
        x = np.random.randint(0, mission["map_size"])
        y_pos = np.random.randint(0, mission["map_size"])

        risk = calculate_threat_risk(x, y_pos, threat_zones)

        # Higher risk means worse score
        safety_score = 100 - risk

        X.append([x, y_pos])
        y.append(safety_score)

    X = np.array(X)
    y = np.array(y)

    model = RandomForestRegressor(n_estimators=300, random_state=42)
    model.fit(X, y)

    os.makedirs("models", exist_ok=True)
    joblib.dump(model, "models/swarm_policy.pkl")

    print("✅ Swarm AI policy trained and saved: models/swarm_policy.pkl")

if __name__ == "__main__":
    train_policy()
