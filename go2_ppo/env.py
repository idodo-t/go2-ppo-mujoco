"""Small, dependency-light environment contract for a MuJoCo robot model."""

from dataclasses import dataclass


@dataclass
class VelocityTrackingSpec:
    target_speed: float = 0.5
    max_episode_steps: int = 1000

    def velocity_reward(self, achieved_speed: float) -> float:
        return -abs(self.target_speed - achieved_speed)
