from go2_ppo.env import VelocityTrackingSpec


def test_velocity_reward_prefers_target_speed() -> None:
    spec = VelocityTrackingSpec(target_speed=0.5)
    assert spec.velocity_reward(0.5) > spec.velocity_reward(0.0)
