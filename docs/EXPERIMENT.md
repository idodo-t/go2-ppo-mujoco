# Experimental protocol

## Objective

Train and evaluate a velocity-tracking policy for a Go2 model in MuJoCo. The protocol separates policy learning, reward design, environment dynamics, and reporting.

## Variables

- Target forward velocity
- Observation history length
- PPO clip ratio
- Learning rate
- Reward coefficients
- Random seed
- Terrain/dynamics parameters

## Metrics

- Mean and standard deviation of forward velocity error
- Episode return
- Mean episode length
- Survival/fall rate
- Policy loss and value loss
- Smoothness of commands and actions

## Reproducibility

Record the Git commit, Python version, dependency versions, seed, model checksum, command line, and environment configuration. Save one configuration file per run.

## Reporting rule

Do not publish curves or success claims until the corresponding run artifacts, seeds, and evaluation script are available.
