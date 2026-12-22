import numpy as np

def simulate_naive(delta, s0=100, T=1, dt=0.005, sigma=2, A=140, k=1.5, seed=None):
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
            q[i+1] -= 1
            cash[i+1] += ask[i]
        if Ub < p:
            q[i+1] += 1
            cash[i+1] -= bid[i]
    bid[-1] = mid[-1] - delta
    ask[-1] = mid[-1] + delta
    pnl = cash + q * mid
    return {"t": t, "mid": mid, "bid": bid, "ask": ask, "q": q, "cash": cash, "pnl": pnl} 