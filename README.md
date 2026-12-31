# Go2 PPO in MuJoCo

Reproducible PPO training scaffold for velocity-tracking locomotion with a MuJoCo Go2 model.

## Quick start

```bash
python -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -m go2_ppo.train --steps 10000 --seed 7
pytest -q
```

Download or select a compatible Go2 MJCF model in `assets/` and set `--model`. The repository intentionally contains no fabricated benchmark results.

## Project structure

- `go2_ppo/train.py`: PPO training entry point
- `go2_ppo/env.py`: velocity-tracking environment wrapper
- `tests/`: smoke tests

## Documentation

- [Experimental protocol](docs/EXPERIMENT.md)
- [Known limitations](docs/LIMITATIONS.md)

## Status

This repository is a reproducible training/evaluation scaffold. It does not include fabricated learning curves, benchmark claims, or a proprietary Go2 model.
