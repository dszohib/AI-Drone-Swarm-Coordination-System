import os

def run_pipeline():
    print("\n🚀 Running AI Drone Swarm Coordination Pipeline...\n")

    print("STEP 1: Generating Mission Config...")
    os.system("python generate_mission.py")

    print("\nSTEP 2: Training AI Swarm Policy...")
    os.system("python train_policy.py")

    print("\nSTEP 3: Simulating Drone Swarm...")
    os.system("python simulate_swarm.py")

    print("\nSTEP 4: Plotting Swarm Graphs...")
    os.system("python plot_graphs.py")

    print("\nSTEP 5: Generating Mission Report...")
    os.system("python generate_report.py")

    print("\n✅ PIPELINE COMPLETED SUCCESSFULLY!")
    print("📌 Check outputs/ folder for results.\n")

if __name__ == "__main__":
    run_pipeline()
