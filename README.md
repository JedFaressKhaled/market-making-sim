# Market-Making Simulation: Avellaneda–Stoikov vs a Naive Quoter

Monte Carlo simulation of a market maker who continuously quotes a bid and an
ask around a random-walk mid-price. It compares a fixed-spread strategy with
the inventory-aware strategy of Avellaneda & Stoikov (2008), sweeps the risk
aversion γ, and extends the model with adverse selection (informed order flow).
Simple back-of-envelope formulas are checked against the simulations at each step.

**Headline:** Inventory control sacrifices ~5% of mean PnL while reducing its standard 
deviation by ~47%, increasing the mean-to-volatility ratio from 5.3 to 9.5. It also 
maintains positive expected PnL under adverse selection, even when the naive strategy 
approaches break-even.

## 1. Background: what a market maker does
A market maker posts a bid below and an ask above the mid and in return earns the
spread on round trips. However, fills arrive randomly, so inventory q builds up and
exposes the market maker to price moves (inventory risk). Trade-off: tight quotes leads 
to many fills but small margin, while wide quotes leads to large margin but few fills.

## 2. Model
| Component | Specification |
|---|---|
| Mid-price | Arithmetic Brownian motion, discretised: s_{n+1} = s_n + σ√dt·Z_n, Z_n ~ N(0,1) |
| Order arrivals | Poisson with intensity λ(δ) = A·e^(−kδ), δ = distance of the quote from the mid |
| Fills per step | Each side filled with probability λ(δ)·dt (independent uniform draws) |
| Bookkeeping | Bid filled: q += 1, cash −= bid. Ask filled: q −= 1, cash += ask |
| PnL | cash + q·s (inventory marked to the mid) |
| Order of events in a step | set quotes from current s, q, t → check fills → update q, cash → move s |

Parameters (as in the original paper): s0 = 100, T = 1, dt = 0.005 (200 steps),
σ = 2, A = 140, k = 1.5.

## 3. Strategies
**Naive:** quotes s ± δ with constant δ = 0.75, ignoring inventory.

**Avellaneda–Stoikov:** the agent maximises expected exponential utility
E[−exp(−γ·X_T)], where γ is risk aversion. The approximate solution quotes
symmetrically around a *reservation price*:

- r = s − q·γ·σ²·(T − t)
- total spread = γσ²(T − t) + (2/γ)·ln(1 + γ/k)
- bid = r − spread/2, ask = r + spread/2

When long (q > 0), r < s, so both quotes shift down, making selling more likely 
and buying less likely, which pulls q back to 0. The effect fades as t → T. 
Worked example: s = 100, q = +3, t = 0.5, γ = 0.1 gives r = 99.4, spread = 1.49, 
bid = 98.65, ask = 100.15, so the ask is filled ~6× more often than the bid 
(0.56 vs 0.09 per step).

**Baseline spread comparison:** At γ = 0.1, the A–S total spread decreases from 
approximately 1.69 at t = 0 to 1.29 at maturity. The naive strategy uses a constant 
total spread of 1.5, providing a comparable baseline quoting width while retaining 
a fundamentally different inventory policy.

## 4. Single run (same seed for both strategies)
| Naive | Avellaneda–Stoikov |
|---|---|
| ![Naive run](figures/naive_run.png) | ![A–S run](figures/as_run.png) |

On the same price path, naive inventory drifts to −11 while A–S
stays between −4 and +2; final PnL is ≈68 for both. The dashed line is the
reservation price r, which sits above the mid when short.

## 5. Monte Carlo comparison (1,000 runs each)
Both strategies are run on seeds 0–999, so each pair faces the *same* price path
and random draws (**common random numbers**, a variance-reduction technique that
sharpens the comparison).

| Strategy | Mean PnL | Std PnL | Mean \|q_T\| | Std q_T | Mean/Std |
|---|---|---|---|---|---|
| Naive (δ = 0.75) | 68.2 | 12.8 | 6.5 | 8.1 | 5.3 |
| A–S (γ = 0.1) | 64.8 | 6.8 | 2.3 | 2.9 | 9.5 |

![PnL histograms](figures/pnl_hist_comparison.png)

- A–S gives up ~5% of mean PnL but cuts PnL std by ~47% and inventory 
  std by ~64%; the risk-adjusted ratio goes from 5.3 to 9.5.
- The naive histogram exhibits substantially greater dispersion and 
  more extreme outcomes (≈22 to ≈120), while A–S is a tall, narrow peak.

**Sanity checks**
- *Spread income:* each side fills with probability 140·e^(−1.5·0.75)·0.005 ≈ 0.23
  per step, so ≈45 fills per side, each earning 0.75, gives ≈68, which matches the
  naive mean PnL of 68.2.
- *Gaussian inventory:* for a normal variable E|X| = σ√(2/π) ≈ 0.80σ;
  0.80 × 8.08 = 6.46 vs measured mean |q_T| = 6.48.

## 6. Risk aversion sweep
| γ | Mean PnL | Std PnL | Std q_T | Mean/Std |
|---|---|---|---|---|
| 0.01 | 68.3 | 9.1 | 5.2 | 7.5 |
| 0.05 | 66.6 | 7.3 | 3.5 | 9.1 |
| 0.1 | 64.8 | 6.8 | 2.9 | 9.5 |
| 0.5 | 48.5 | 6.2 | 2.0 | 7.8 |
| 1.0 | 31.4 | 4.9 | 1.7 | 6.5 |

![Gamma frontier](figures/gamma_frontier.png)

- Higher γ lowers both mean and std (a risk–return trade-off), because quotes get wider
  (fewer fills) and inventory is pushed back harder.
- The risk-adjusted ratio peaks around γ ≈ 0.1: too small, and there's too much inventory
  risk, but too large, and the spread is so wide that the market maker barely trades.
- Even γ = 0.01 keeps naive's mean (68.3 vs 68.2) while cutting std from 12.8 to 9.1, so 
  a small inventory skew is almost free risk reduction.

## 7. Extension: adverse selection
Some traders are informed: after they trade with the market maker, the price moves
against it. Modelled with one parameter κ: after an ask fill the mid jumps up by κ,
after a bid fill it drops by κ (κ = 0 recovers the base model).

| κ | Naive mean | Naive std | A–S mean | A–S std |
|---|---|---|---|---|
| 0 | 68.2 | 12.8 | 64.8 | 6.8 |
| 0.25 | 51.2 | 17.1 | 54.2 | 6.5 |
| 0.5 | 34.3 | 26.2 | 43.7 | 6.6 |
| 0.75 | 17.3 | 36.7 | 33.2 | 7.2 |
| 1.0 | 0.4 | 47.7 | 22.6 | 8.1 |
| 1.25 | −16.6 | 58.8 | 12.1 | 9.2 |

![Adverse selection](figures/adverse_selection.png)

- Naive breaks even at κ ≈ 1.0 and its std explodes (12.8 → 58.8) while
  A–S beats naive on mean for κ ≳ 0.1 and A–S PnL volatility increases 
  much more moderately (6.8 → 9.2), compared with the naive strategy.
- Inventory control, originally designed to mitigate price risk, also reduces 
  exposure to adverse selection. Across the simulations, E[q_T²] is approximately 
  9 for A–S versus 65 for the naive strategy, indicating substantially lower inventory 
  exposure under A–S.

**Back-of-envelope theory (naive strategy, q₀ = 0).** One ask fill changes the PnL by
δ − κ + q·κ (q = inventory before the trade). Summing over fills, using
(q − 1)² − q² = −2q + 1:

E[PnL] ≈ N·(δ − κ/2) − (κ/2)·E[q_T²] + κ·N_double

with N = 2·200·p ≈ 91 expected fills, p = A·e^(−kδ)·dt ≈ 0.23, and
N_double = 200·p² ≈ 10 steps where both sides fill at once.

My first estimate (without the N_double term) predicted a slope of ≈ −77.5 per 
unit κ, 13% steeper than the simulated ≈ −68. I traced the gap to steps where 
both sides fill simultaneously: both quotes were set before either price impact, 
so the impacts cancel. With that correction, theory gives break-even κ ≈ 1.01, 
matching the simulation.

## 8. Tests
`pytest` runs 4 unit tests (`test_simulator.py`):
- same seed gives identical results (reproducibility)
- inventory changes by only −1, 0 or +1 per step
- PnL = cash + q·mid at every step
- zero arrival intensity (A = 0) gives exactly zero PnL

## 9. Limitations and possible extensions

The simulator is designed to study the inventory-risk and adverse-selection trade-offs in the Avellaneda–Stoikov framework. Several assumptions simplify the market dynamics and execution process:

- **Simplified price dynamics:** The mid-price follows an arithmetic Brownian motion with constant volatility. This excludes volatility clustering, jumps and regime changes commonly observed in financial markets. A natural extension would be to introduce stochastic volatility or jump-diffusion processes.

- **Simplified execution model:** Order arrivals are simulated through independent Bernoulli draws, with at most one unit filled per side per time step. The model does not account for queue priority, partial fills, latency or transaction costs. Incorporating a limit order book with price-time priority would provide a more realistic execution framework.

- **Unbounded inventory:** Although the Avellaneda–Stoikov strategy penalises inventory risk through its reservation price, neither strategy enforces a hard position limit. In practice, market makers face capital, margin and risk constraints. Introducing inventory bounds would allow us to study how optimal quoting behaviour changes near these limits.

- **Fixed model parameters:** Parameters are taken from the original paper rather than estimated from empirical order-book data. In particular, volatility and order-arrival parameters are assumed constant throughout the simulation. A further extension would be to calibrate these parameters from market data and allow them to evolve with market conditions.

## 10. How to run
```bash
git clone https://github.com/JedFaressKhaled/market-making-sim.git
cd market-making-sim
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python plot_one_run.py        # single-run figures
python monte_carlo.py         # naive vs A–S comparison and γ sweep
python adverse_selection.py   # adverse-selection experiment
pytest                        # unit tests
```
All runs are seeded, so results are reproducible.

## 11. Repository structure
```
simulator.py           simulate_naive(), simulate_as() (both accept kappa)
plot_one_run.py        single-run plots (naive_run.png, as_run.png)
monte_carlo.py         thousand_runs(), head-to-head comparison, γ sweep
adverse_selection.py   κ sweep and theory comparison
test_simulator.py      unit tests
figures/               all generated plots
```

## Reference
M. Avellaneda & S. Stoikov, "High-frequency trading in a limit order book",
*Quantitative Finance* 8(3), 217–224, 2008.
