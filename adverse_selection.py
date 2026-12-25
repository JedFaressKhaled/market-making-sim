"""Adverse-selection experiment: mean PnL of both strategies vs price impact kappa, compared with theory."""

import matplotlib.pyplot as plt
import numpy as np
import simulator as sim
import os
from monte_carlo import thousand_runs

kappas = np.array([0, 0.25, 0.5, 0.75, 1.0, 1.25])

mean_pnl_naive = np.zeros(len(kappas))
mean_pnl_as = np.zeros(len(kappas))

for i in range(len(kappas)):
    pnl_naive, q_naive = thousand_runs(f"Naive, κ={kappas[i]}", sim.simulate_naive, 0.75, kappa=kappas[i])
    pnl_as, q_as = thousand_runs(f"A-S, κ={kappas[i]}", sim.simulate_as, 0.1, kappa=kappas[i])
    mean_pnl_naive[i] = np.mean(pnl_naive)
    mean_pnl_as[i] = np.mean(pnl_as)

plt.figure(figsize=(12, 10))
plt.plot(kappas, mean_pnl_naive, "o-", label="Naive (δ=0.75)")
plt.plot(kappas, mean_pnl_as, "o-", label="A–S (γ=0.1)")

p = 140*np.exp(-1.5*0.75)*0.005          # fill probability per side per step
n_steps = 200
N = 2*n_steps*p                          # expected number of fills, about 91
N_double = n_steps*p**2                  # steps where both sides fill, about 10
Eq2 = 8.08**2                            # or np.mean(q_naive**2) from the κ=0 run

theory_v1 = N*(0.75 - kappas/2) - (kappas/2)*Eq2
theory_v2 = theory_v1 + kappas*N_double

plt.plot(kappas, theory_v1, ":", color="gray", label="Naive, theory (first estimate)")
plt.plot(kappas, theory_v2, "--", color="green", label="Naive, theory (with simultaneous fills)")

plt.axhline(0, color="gray", linestyle="--")
    
plt.xlabel('κ (price impact per fill)', fontsize = 18)
plt.ylabel('Mean PnL (1,000 runs)', fontsize = 18)
plt.legend(fontsize=18)
plt.tick_params(labelsize=18)
plt.title('Mean PnL under adverse selection', fontsize = 18)

os.makedirs("figures", exist_ok=True)
plt.tight_layout()
plt.savefig("figures/adverse_selection.png", dpi=150)
    
plt.close()