import matplotlib.pyplot as plt
import numpy as np
import simulator as sim
import os

def thousand_runs(name, function, parameter, **kwargs):
    n_runs = 1000
    final_pnl = np.zeros(n_runs)
    final_q = np.zeros(n_runs)

    for i in range(n_runs):
        data = function(parameter, seed=i, **kwargs)
        final_pnl[i] = data["pnl"][-1]
        final_q[i] = data["q"][-1]

    abs_final_q = np.abs(final_q)
    mean_val_abs_q = np.mean(abs_final_q)
    std_val_q = np.std(final_q)

    mean_val_pnl = np.mean(final_pnl)
    std_val_pnl = np.std(final_pnl)

    print(name)
    print("Mean PnL | Std PnL | Mean |q_T| | Std q_T | Ratio mean/std of PnL")
    print(f"{mean_val_pnl:.2f} | {std_val_pnl:.2f} | {mean_val_abs_q:.2f} | {std_val_q:.2f} | {(mean_val_pnl/std_val_pnl):.2f}")

    return final_pnl, final_q

if __name__ == "__main__":
    pnl_naive, q_naive = thousand_runs("Naive", sim.simulate_naive, 0.75)
    pnl_as, q_as = thousand_runs("A-S", sim.simulate_as, 0.1)

#OUTPUT:
#
#Naive
# Mean PnL | Std PnL | Mean |q_T| | Std q_T | Ratio mean/std of PnL
#  68.16   |  12.78  |    6.48    |  8.08   |         5.33
#
#A-S
# Mean PnL | Std PnL | Mean |q_T| | Std q_T | Ratio mean/std of PnL
#  64.76   |   6.79  |    2.34    |  2.93   |         9.53

    plt.figure(figsize = (15,7))
    bins = np.linspace(min(pnl_naive.min(), pnl_as.min()), max(pnl_naive.max(), pnl_as.max()), 60)
    plt.hist(pnl_naive, bins=bins, alpha=0.5, label="Naive (δ=0.75)")
    plt.hist(pnl_as, bins=bins, alpha=0.5, label="A-S (γ=0.1)")
    plt.xlabel("final PnL", fontsize = 18)
    plt.legend(fontsize=18)
    plt.tick_params(labelsize=18)
    plt.title('Final PnL over 1,000 runs', fontsize = 18)

    os.makedirs("figures", exist_ok=True)
    plt.tight_layout()
    plt.savefig("figures/pnl_hist_comparaison.png", dpi=150)

    plt.close()

    gamma = [0.01, 0.05, 0.1, 0.5, 1.0]
    mean_pnl = np.zeros(len(gamma))
    std_pnl = np.zeros(len(gamma))
    std_q = np.zeros(len(gamma))

    for i in range(len(gamma)):
        pnl, q = thousand_runs(f"A-S, γ={gamma[i]}", sim.simulate_as, gamma[i])
        std_pnl[i] = np.std(pnl)
        mean_pnl[i] = np.mean(pnl)
        std_q[i] = np.std(q)

    plt.figure(figsize=(12, 10))

    plt.subplot(211)
    plt.plot(std_pnl, mean_pnl, marker='o', linestyle='')
    for x, y, g in zip(std_pnl, mean_pnl, gamma):
        plt.annotate(
            f'γ={g}',
            (x, y),
            textcoords='offset points',
            xytext=(0, 8),
            ha='center',
            fontsize=14,
        )
    plt.xlabel('Standard deviation of the PnL', fontsize = 18)
    plt.ylabel('Mean of the PnL', fontsize = 18)
    plt.tick_params(labelsize=18)
    plt.title('Risk–return frontier', fontsize = 18)

    plt.subplot(212)
    plt.scatter(gamma, std_q)
    plt.xscale("log")
    plt.ylabel('Standard deviation of q_T', fontsize = 18)
    plt.xlabel('γ (log-scale)', fontsize = 18)
    plt.tick_params(labelsize=18)
    plt.title('Inventory risk vs γ', fontsize = 18)

    plt.suptitle('Gamma frontier', fontsize=16)
    plt.tight_layout()
    plt.savefig('figures/gamma_frontier.png', dpi=150)
    plt.close()


