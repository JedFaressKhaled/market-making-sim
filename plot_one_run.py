import matplotlib.pyplot as plt
import numpy as np
import simulator as sim

data = sim.simulate_naive(0.75, seed=42)
# data = {"t": t, "mid": mid, "bid": bid, "ask": ask, "q": q, "cash": cash, "pnl": pnl} 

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

import os
os.makedirs("figures", exist_ok=True)
plt.tight_layout()
plt.savefig("figures/naive_run.png", dpi=150)
    
plt.show()