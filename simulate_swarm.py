import os
import json
import joblib
import numpy as np
import pandas as pd

def calculate_distance(a, b):
    return np.sqrt((a[0] - b[0])**2 + (a[1] - b[1])**2)

def simulate_swarm(steps=60):
    with open("data/mission_config.json", "r", encoding="utf-8") as f:
        mission = json.load(f)

    policy_model = joblib.load("models/swarm_policy.pkl")

    targets = mission["targets"]
    map_size = mission["map_size"]

    drones = []
    for idx, pos in enumerate(mission["start_positions"]):
        drones.append({
            "drone_id": idx + 1,
            "x": pos["x"],
            "y": pos["y"],
            "target_index": idx % len(targets)
        })

    records = []

    for step in range(steps):
        for drone in drones:
            current_x = drone["x"]
            current_y = drone["y"]
            target = targets[drone["target_index"]]

            # Candidate moves
            candidates = [
                (current_x + 1, current_y),
                (current_x - 1, current_y),
                (current_x, current_y + 1),
                (current_x, current_y - 1),
                (current_x + 1, current_y + 1),
                (current_x - 1, current_y - 1),
                (current_x + 1, current_y - 1),
                (current_x - 1, current_y + 1),
            ]

            # Keep inside map
            candidates = [(x, y) for x, y in candidates if 0 <= x < map_size and 0 <= y < map_size]

            best_move = (current_x, current_y)
            best_score = -999999

            for move in candidates:
                safety_score = policy_model.predict([[move[0], move[1]]])[0]

                dist_to_target = calculate_distance(move, (target["x"], target["y"]))

                # collision penalty
                collision_penalty = 0
                for other in drones:
                    if other["drone_id"] != drone["drone_id"]:
                        if calculate_distance(move, (other["x"], other["y"])) < 2:
                            collision_penalty += 40

                final_score = safety_score - dist_to_target * 1.5 - collision_penalty

                if final_score > best_score:
                    best_score = final_score
                    best_move = move

            drone["x"], drone["y"] = best_move

            # if reached target
            if calculate_distance(best_move, (target["x"], target["y"])) < 3:
                drone["target_index"] = (drone["target_index"] + 1) % len(targets)

            records.append({
                "step": step,
                "drone_id": drone["drone_id"],
                "x": drone["x"],
                "y": drone["y"],
                "target_x": target["x"],
                "target_y": target["y"],
                "move_score": best_score
            })

    df = pd.DataFrame(records)

    os.makedirs("outputs", exist_ok=True)
    df.to_csv("outputs/drone_paths.csv", index=False)

    print("✅ Swarm simulation completed. Paths saved: outputs/drone_paths.csv")

    return df

if __name__ == "__main__":
    simulate_swarm()
