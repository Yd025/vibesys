"""The fpga-hls matmul example's objective: deterministic latency with a declared noise floor."""

import tomllib
from pathlib import Path

_TASK = Path(__file__).resolve().parents[2] / "examples/fpga-hls/matmul/.vibesys/tasks/basys3"


def test_the_deterministic_latency_objective_declares_a_noise_floor() -> None:
    # Co-simulation reports the same cycle count on every run, so without a floor
    # no comparison can reach a verdict (docs/running-vibesys.md, "relative_noise").
    objectives = tomllib.loads((_TASK / "objectives.toml").read_text(encoding="utf-8"))

    assert objectives == {
        "objective": [{"name": "latency_cycles", "direction": "min"}],
        "pareto": {"relative_noise": 0.01},
    }
