"""Market-making simulators: a naive fixed-spread quoter and the Avellaneda-Stoikov strategy."""

import numpy as np

def simulate_naive(delta, kappa=0, s0=100, T=1, dt=0.005, sigma=2, A=140, k=1.5, seed=None):
    """Simulate a market maker quoting mid +/- delta; kappa is the price impact per fill (adverse selection)."""
    rng = np.random.default_rng(seed)
    n_steps = int(round(T/dt))
    Z = rng.standard_normal(n_steps)
    t = np.linspace(0, T, n_steps + 1)

    mid = np.zeros(n_steps + 1)
    mid[0] = s0
    q = np.zeros(n_steps + 1)
    q[0] = 0
    cash = np.zeros(n_steps + 1)
    cash[0] = 0
    bid = np.zeros(n_steps + 1)
    ask = np.zeros(n_steps + 1)
    p = A*np.exp(-k*delta)*dt
    for i in range(n_steps): 
        mid[i+1] = mid[i] + sigma*np.sqrt(dt)*Z[i]
        bid[i] = mid[i] - delta
        ask[i] = mid[i] + delta
        Ua = rng.uniform()
        Ub = rng.uniform()
        q[i+1] = q[i]
        cash[i+1] = cash[i]
        if Ua < p:
            mid[i+1] += kappa
            q[i+1] -= 1
            cash[i+1] += ask[i]
        if Ub < p:
            mid[i+1] -= kappa
            q[i+1] += 1
            cash[i+1] -= bid[i]
    bid[-1] = mid[-1] - delta
    ask[-1] = mid[-1] + delta
    pnl = cash + q * mid
    return {"t": t, "mid": mid, "bid": bid, "ask": ask, "q": q, "cash": cash, "pnl": pnl} 

def simulate_as(gamma, kappa=0, s0=100, T=1, dt=0.005, sigma=2, A=140, k=1.5, seed=None):
    """Simulate the Avellaneda-Stoikov strategy with risk aversion gamma; kappa is the price impact per fill."""
    rng = np.random.default_rng(seed)
    n_steps = int(round(T/dt))
    Z = rng.standard_normal(n_steps)
    t = np.linspace(0, T, n_steps + 1)

    mid = np.zeros(n_steps + 1)
    mid[0] = s0
    r = np.zeros(n_steps + 1)
    q = np.zeros(n_steps + 1)
    q[0] = 0
    cash = np.zeros(n_steps + 1)
    cash[0] = 0
    bid = np.zeros(n_steps + 1)
    ask = np.zeros(n_steps + 1)
    for i in range(n_steps): 
        mid[i+1] = mid[i] + sigma*np.sqrt(dt)*Z[i]
        r[i] = mid[i] - q[i]*gamma*(sigma**2)*(T-t[i])
        spread = gamma*(sigma**2)*(T-t[i]) + (2/gamma)*np.log(1+gamma/k)
        bid[i] = r[i] - spread/2
        ask[i] = r[i] + spread/2
        delta_a = ask[i] - mid[i]
        delta_b = mid[i] - bid[i]
        p_a = A*np.exp(-k*delta_a)*dt
        p_b = A*np.exp(-k*delta_b)*dt
        Ua = rng.uniform()
        Ub = rng.uniform()
        q[i+1] = q[i]
        cash[i+1] = cash[i]
        if Ua < p_a:
            mid[i+1] += kappa
            q[i+1] -= 1
            cash[i+1] += ask[i]
        if Ub < p_b:
            mid[i+1] -= kappa
            q[i+1] += 1
            cash[i+1] -= bid[i]
    r[-1] = mid[-1] - q[-1]*gamma*(sigma**2)*(T-t[-1])
    spread = gamma*(sigma**2)*(T-t[-1]) + (2/gamma)*np.log(1+gamma/k)
    bid[-1] = r[-1] - spread/2
    ask[-1] = r[-1] + spread/2
    pnl = cash + q * mid
    return {"t": t, "mid": mid, "r": r,"bid": bid, "ask": ask, "q": q, "cash": cash, "pnl": pnl} 