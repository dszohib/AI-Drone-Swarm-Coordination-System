import os
import pandas as pd

def generate_report():
    if not os.path.exists("outputs/drone_paths.csv"):
        raise FileNotFoundError("❌ drone_paths.csv not found. Run simulate_swarm.py first.")

    df = pd.read_csv("outputs/drone_paths.csv")

    total_steps = df["step"].max() + 1
    total_drones = df["drone_id"].nunique()

    avg_score = df["move_score"].mean()
    min_score = df["move_score"].min()
    max_score = df["move_score"].max()

    report_lines = []
    report_lines.append("AI DRONE SWARM COORDINATION - MISSION REPORT")
    report_lines.append("=" * 80)
    report_lines.append(f"Total Drones Deployed: {total_drones}")
    report_lines.append(f"Total Simulation Steps: {total_steps}")
    report_lines.append(f"Average Move Score: {avg_score:.2f}")
    report_lines.append(f"Max Move Score: {max_score:.2f}")
    report_lines.append(f"Min Move Score: {min_score:.2f}")
    report_lines.append("=" * 80)

    report_lines.append("\nDRONE FINAL POSITIONS:\n")

    final_positions = df[df["step"] == df["step"].max()]

    for _, row in final_positions.iterrows():
        report_lines.append(f"Drone {int(row['drone_id'])} Final Position -> X: {row['x']}, Y: {row['y']}")

    report_lines.append("\n" + "=" * 80)
    report_lines.append("OUTPUT FILES GENERATED:")
    report_lines.append(" - outputs/drone_paths.csv")
    report_lines.append(" - outputs/swarm_paths.png")
    report_lines.append(" - outputs/risk_heatmap.png")
    report_lines.append(" - outputs/mission_report.txt")
    report_lines.append("=" * 80)

    os.makedirs("outputs", exist_ok=True)

    with open("outputs/mission_report.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(report_lines))

    print("✅ Mission report generated: outputs/mission_report.txt")

if __name__ == "__main__":
    generate_report()
