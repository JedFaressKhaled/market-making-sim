"""Plot a single simulated run (mid, quotes, inventory, PnL) for each strategy."""

import matplotlib.pyplot as plt
import numpy as np
import simulator as sim

def plot_run(data, title, filename):
    """Plot mid/bid/ask (and reservation price if present), inventory and PnL for one run, and save it."""
    plt.figure(figsize=(12, 10))

    plt.subplot(311)
    plt.plot(data["t"], data["mid"], label = 'Mid')
    plt.plot(data["t"], data["bid"], label = 'Bid')
    plt.plot(data["t"], data["ask"], label = 'Ask')
    plt.legend(fontsize = 18)
    plt.xlabel('t', fontsize = 18)
    plt.tick_params(labelsize=18)
    plt.title('The mid, bid and ask over time', fontsize = 18)
    
    plt.subplot(312)
    plt.step(data["t"], data["q"], where="post")
    plt.ylabel('q', fontsize = 18)
    plt.xlabel('t', fontsize = 18)
    plt.tick_params(labelsize=18)
    plt.title('The inventory q over time', fontsize = 18)

    plt.subplot(313)
    plt.plot(data["t"], data["pnl"])
    plt.ylabel('PnL', fontsize = 18)
    plt.xlabel('t', fontsize = 18)
    plt.tick_params(labelsize=18)
    plt.title('The profit and loss (PnL) over time', fontsize = 18)

    if "r" in data:
        plt.subplot(311)
        plt.plot(data["t"], data["r"], "--", label="Reservation price")
        plt.legend()
    plt.suptitle(title, fontsize=16)
    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    plt.close()

plot_run(sim.simulate_naive(0.75, seed=42), "Naive, δ = 0.75", "figures/naive_run.png")
plot_run(sim.simulate_as(0.1, seed=42), "Avellaneda–Stoikov, γ = 0.1", "figures/as_run.png")