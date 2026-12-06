import pytest

from mixcoatl.search import run_bls


@pytest.mark.pending
def test_bls_recovers_injected_period(synthetic_transit):
    s = synthetic_transit
    res = run_bls(s["time"], s["flux"], 0.5, 10.0, [0.08, 0.12, 0.16])
    assert abs(res.period - s["period"]) / s["period"] < 1e-3
