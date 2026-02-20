import os
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def plot_graphs():
    if not os.path.exists("outputs/drone_paths.csv"):
        raise FileNotFoundError("❌ drone_paths.csv not found. Run simulate_swarm.py first.")

    df = pd.read_csv("outputs/drone_paths.csv")

    with open("data/mission_config.json", "r", encoding="utf-8") as f:
        mission = json.load(f)

    map_size = mission["map_size"]
    threat_zones = mission["threat_zones"]
    targets = mission["targets"]

    os.makedirs("outputs", exist_ok=True)

    # --- Plot Drone Paths ---
    plt.figure(figsize=(10, 8))

    for drone_id in df["drone_id"].unique():
        drone_df = df[df["drone_id"] == drone_id]
        plt.plot(drone_df["x"], drone_df["y"], marker="o", markersize=2, linewidth=1, label=f"Drone {drone_id}")

    # Plot targets
    for t in targets:
        plt.scatter(t["x"], t["y"], s=120, marker="X")
        plt.text(t["x"] + 1, t["y"] + 1, f"T{t['priority']}", fontsize=10)

    # Plot threat zones
    for zone in threat_zones:
        circle = plt.Circle((zone["x"], zone["y"]), zone["radius"], fill=False, linewidth=2)
        plt.gca().add_patch(circle)
        plt.text(zone["x"], zone["y"], f"D{zone['danger_level']}", fontsize=9)

    plt.xlim(0, map_size)
    plt.ylim(0, map_size)
    plt.title("AI Drone Swarm Paths + Threat Zones")
    plt.xlabel("X Coordinate")
    plt.ylabel("Y Coordinate")
    plt.legend(loc="upper left", fontsize=8)
    plt.tight_layout()
    plt.savefig("outputs/swarm_paths.png")
    plt.close()

    # --- Risk Heatmap ---
    heatmap = np.zeros((map_size, map_size))

    for zone in threat_zones:
        for x in range(map_size):
            for y in range(map_size):
                dist = np.sqrt((x - zone["x"])**2 + (y - zone["y"])**2)
                if dist <= zone["radius"]:
                    heatmap[y, x] += zone["danger_level"] * (zone["radius"] - dist + 1)

    plt.figure(figsize=(10, 8))
    plt.imshow(heatmap, origin="lower")
    plt.title("Threat Risk Heatmap (Enemy Radar Zones)")
    plt.xlabel("X Coordinate")
    plt.ylabel("Y Coordinate")
    plt.tight_layout()
    plt.savefig("outputs/risk_heatmap.png")
    plt.close()

    print("✅ Graphs saved successfully:")
    print("   outputs/swarm_paths.png")
    print("   outputs/risk_heatmap.png")

if __name__ == "__main__":
    plot_graphs()
