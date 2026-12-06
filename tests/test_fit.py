import pytest

from mixcoatl.fit import fit_transit


@pytest.mark.pending
def test_fit_recovers_radius_ratio(synthetic_transit):
    s = synthetic_transit
    initial = {"t0": s["t0"], "period": s["period"], "rp_rs": 0.1, "a_rs": 10.0, "inc": 89.0}
    res = fit_transit(s["time"], s["flux"], None, initial, [0.4, 0.25])
    assert abs(res.rp_rs - 0.1) / 0.1 < 0.02  # profundidad 0.01 -> Rp/R* ~ 0.1
