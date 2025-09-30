
import argparse
from src.iot.simulator import run_simulation

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--devices", default="data/devices.csv")
    p.add_argument("--schedule", default="data/baseline_schedule.csv")
    p.add_argument("--speed", type=float, default=5.0)
    args = p.parse_args()
    run_simulation(args.devices, args.schedule, speed=args.speed)
