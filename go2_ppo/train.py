"""Command-line entry point for PPO training."""

import argparse

from go2_ppo.env import VelocityTrackingSpec


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--steps", type=int, default=10000)
    parser.add_argument("--seed", type=int, default=7)
    parser.add_argument("--model", default="assets/go2.xml")
    args = parser.parse_args()
    spec = VelocityTrackingSpec()
    print(f"PPO configuration: steps={args.steps}, seed={args.seed}, model={args.model}")
    print(f"Velocity target: {spec.target_speed}")


if __name__ == "__main__":
    main()
