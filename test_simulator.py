"""Unit tests for simulator.py (run with: pytest)."""

import numpy as np
import simulator as sim

def test_seed():
    """The same seed must give identical results."""
    seed = 67
    result_1 = sim.simulate_naive(0.75, seed=seed)
    result_2 = sim.simulate_naive(0.75, seed=seed)

    seed = 48
    result_3 = sim.simulate_as(0.1, seed=seed)
    result_4 = sim.simulate_as(0.1, seed=seed)

    for key in result_1:
        np.testing.assert_array_equal(result_1[key], result_2[key])
    for key in result_3:
            np.testing.assert_array_equal(result_3[key], result_4[key])

def test_q_step_increment():
    """Inventory can only change by -1, 0 or +1 per step."""
    data_naive = sim.simulate_naive(0.75, seed=42)
    q_naive = data_naive["q"]

    data_as = sim.simulate_as(0.1, seed=42)
    q_as = data_as["q"]

    diffs = np.diff(q_naive)
    assert np.all(np.isin(diffs, [-1, 0, 1])), f"Found invalid steps: {diffs[~np.isin(diffs, [-1, 0, 1])]}"

    diffs2 = np.diff(q_as)
    assert np.all(np.isin(diffs2, [-1, 0, 1])), f"Found invalid steps: {diffs2[~np.isin(diffs2, [-1, 0, 1])]}"

def test_pnl_formula():
    """PnL must equal cash + q * mid at every step."""
    data_naive = sim.simulate_naive(0.75, seed=42)
    pnl_naive = data_naive["pnl"]
    cash_naive = data_naive["cash"]
    q_naive = data_naive["q"]
    mid_naive = data_naive["mid"]

    data_as = sim.simulate_as(0.1, seed=42)
    pnl_as = data_as["pnl"]
    cash_as = data_as["cash"]
    q_as = data_as["q"]
    mid_as = data_as["mid"]

    np.testing.assert_allclose(pnl_naive, cash_naive + q_naive*mid_naive)
    np.testing.assert_allclose(pnl_as, cash_as + q_as*mid_as)

def test_zero_intensity_gives_zero_pnl():
    """With no order arrivals (A = 0) the PnL must stay exactly 0."""
    data_naive = sim.simulate_naive(0.75, A=0, seed=42)
    pnl_naive = data_naive["pnl"]

    data_as = sim.simulate_as(0.1, A=0, seed=42)
    pnl_as = data_as["pnl"]

    np.testing.assert_array_equal(pnl_naive, 0)
    np.testing.assert_array_equal(pnl_as, 0)