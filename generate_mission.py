import os
import json
import random

def generate_mission():
    random.seed(42)

    mission = {
        "map_size": 100,
        "num_drones": 8,
        "targets": [],
        "threat_zones": [],
        "start_positions": []
    }

    # Targets
    for _ in range(5):
        mission["targets"].append({
            "x": random.randint(60, 95),
            "y": random.randint(60, 95),
            "priority": random.randint(1, 5)
        })

    # Threat Zones (Enemy radar / missile)
    for _ in range(4):
        mission["threat_zones"].append({
            "x": random.randint(20, 80),
            "y": random.randint(20, 80),
            "radius": random.randint(8, 18),
            "danger_level": random.randint(2, 5)
        })

    # Drone starting positions
    for _ in range(mission["num_drones"]):
        mission["start_positions"].append({
            "x": random.randint(0, 15),
            "y": random.randint(0, 15)
        })

    os.makedirs("data", exist_ok=True)

    with open("data/mission_config.json", "w", encoding="utf-8") as f:
        json.dump(mission, f, indent=4)

    print("✅ Mission generated: data/mission_config.json")

if __name__ == "__main__":
    generate_mission()
