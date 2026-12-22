import matplotlib.pyplot as plt
import numpy as np
import simulator as sim

n_runs = 1000
final_pnl = np.zeros(n_runs)
final_q = np.zeros(n_runs)

for i in range(n_runs):
    res = sim.simulate_naive(0.75, seed=i)
    final_pnl[i] = res["pnl"][-1]
    final_q[i] = res["q"][-1]

abs_final_q = np.abs(final_q)

mean_val_pnl = np.mean(final_pnl)
std_val_pnl = np.std(final_pnl)

mean_val_q = np.mean(abs_final_q)
std_val_q = np.std(abs_final_q)

print(f"Mean of PnL: {mean_val_pnl}, standard deviation of PnL: {std_val_pnl}")
print(f"Mean of |q|: {mean_val_q}, standard deviation of |q|: {std_val_q}")

#Output: Mean of PnL: 68.15567354592262, standard deviation of PnL: 12.784056653483667
#        Mean of |q|: 6.484, standard deviation of |q|: 4.827809441144089

plt.figure(figsize = (15,7))
plt.hist(final_pnl, bins=50)
plt.xlabel("final PnL", fontsize = 18)
plt.tick_params(labelsize=18)
plt.title('Histogram of the final Profit and Loss (PnL) over 1000 runs', fontsize = 18)

import os
os.makedirs("figures", exist_ok=True)
plt.tight_layout()
plt.savefig("figures/naive_pnl_hist.png", dpi=150)
    
plt.show()