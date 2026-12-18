"""Run all scenarios, Monte Carlo, sensitivity and grid; write charts + results.json."""
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from dataclasses import replace
from model import SCENARIOS, run, monte_carlo, steady_state_grid, Scenario, by_name

COL = {"Baseline (market path)": "#257de0", "Inflate it away (repression)": "#00b894",
       "Slow burn (higher for longer)": "#f2a600", "Kyle Bass doom": "#ec4647"}
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": "#e6e6e6", "grid.linewidth": 0.8,
                     "axes.edgecolor": "#999", "axes.labelcolor": "#333", "xtick.color": "#666",
                     "ytick.color": "#666", "figure.dpi": 110})

res = {s.name: run(s) for s in SCENARIOS}

# ---------------------------------------------------------------- scenario panels
panels = [("debt_gdp", "Central-government debt, % of GDP"),
          ("interest_tax", "Interest paid, % of general-account tax revenue"),
          ("eff_rate", "Effective interest rate on debt, %"),
          ("r_minus_g", "r − g (effective rate minus nominal growth), pp")]
fig, axs = plt.subplots(2, 2, figsize=(12, 8))
for ax, (k, title) in zip(axs.flat, panels):
    for name, r in res.items():
        ax.plot(r["year"], r[k], color=COL[name], lw=2)
        ax.annotate(f"{r[k][-1]:.0f}" if abs(r[k][-1]) > 10 else f"{r[k][-1]:.1f}",
                    (r["year"][-1], r[k][-1]), xytext=(4, 0), textcoords="offset points",
                    va="center", fontsize=9, color="#333")
    if k == "r_minus_g":
        ax.axhline(0, color="#333", lw=1)
    if k == "interest_tax":
        ax.axhline(100, color="#999", lw=1, ls="--")
        ax.text(2027, 102, "interest = all tax revenue", fontsize=8, color="#666")
    ax.set_title(title, loc="left", fontsize=11)
    ax.set_xticks(range(2027, 2047, 3))
handles = [plt.Line2D([], [], color=c, lw=2) for c in COL.values()]
fig.legend(handles, COL.keys(), loc="lower center", ncol=4, frameon=False)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig("charts/scenarios.png"); plt.close(fig)

# ---------------------------------------------------------------- BOJ + consolidated
fig, axs = plt.subplots(1, 2, figsize=(12, 4.2))
for name, r in res.items():
    axs[0].plot(r["year"], r["boj_net_income"], color=COL[name], lw=2)
    axs[1].plot(r["year"], r["consol_interest_tax"] - r["interest_tax"], color=COL[name], lw=2)
for a in axs: a.set_xticks(range(2027, 2047, 3))
axs[0].axhline(0, color="#333", lw=1)
axs[0].set_title("BOJ net interest income, ¥ tn (negative = losses)", loc="left", fontsize=11)
axs[1].axhline(0, color="#333", lw=1)
axs[1].set_title("Consolidated minus headline interest/tax, pp\n(+ = BOJ reserves make it worse)", loc="left", fontsize=11)
fig.legend(handles, COL.keys(), loc="lower center", ncol=4, frameon=False)
fig.tight_layout(rect=(0, 0.08, 1, 1))
fig.savefig("charts/boj.png"); plt.close(fig)

# ---------------------------------------------------------------- Monte Carlo
base = by_name("Baseline (market path)")
mc = monte_carlo(base, n_sims=4000)
yrs = mc["years"]
fig, axs = plt.subplots(1, 2, figsize=(12, 4.4))
mc_summary = {}
for ax, k, title in [(axs[0], "debt_gdp", "Debt/GDP fan, baseline ± stochastic shocks"),
                     (axs[1], "interest_tax", "Interest/tax fan")]:
    q = np.percentile(mc[k], [5, 25, 50, 75, 95], axis=0)
    ax.fill_between(yrs, q[0], q[4], color="#257de0", alpha=0.15, lw=0, label="5–95%")
    ax.fill_between(yrs, q[1], q[3], color="#257de0", alpha=0.3, lw=0, label="25–75%")
    ax.plot(yrs, q[2], color="#257de0", lw=2, label="median")
    ax.set_title(title, loc="left", fontsize=11)
    ax.set_xticks(range(2027, 2047, 3))
    mc_summary[k] = {str(int(y)): [round(float(v), 1) for v in q[:, i]] for i, y in enumerate(yrs)}
axs[0].legend(frameon=False, loc="upper left")
fig.tight_layout(); fig.savefig("charts/montecarlo.png"); plt.close(fig)

i10 = list(yrs).index(2036); i20 = len(yrs) - 1
probs = {
    "P(debt/GDP higher in 2036 than 2026)": float((mc["debt_gdp"][:, i10] > 203.5).mean()),
    "P(debt/GDP higher in 2046 than 2026)": float((mc["debt_gdp"][:, i20] > 203.5).mean()),
    "P(interest > 50% of tax by 2036)": float((mc["interest_tax"][:, :i10 + 1].max(1) > 50).mean()),
    "P(interest > 50% of tax by 2046)": float((mc["interest_tax"].max(1) > 50).mean()),
    "P(interest > 100% of tax by 2046)": float((mc["interest_tax"].max(1) > 100).mean()),
    "P(debt/GDP > 250% at any point to 2046)": float((mc["debt_gdp"].max(1) > 250).mean()),
}

# ---------------------------------------------------------------- rate-shock sensitivity
shock_rows = []
for bp in [0, 100, 200, 300]:
    sc = replace(base, name=f"+{bp}bp",
                 policy_rate={k: v + bp / 100 for k, v in base.policy_rate.items()},
                 y10={k: v + bp / 100 for k, v in base.y10.items()})
    r = run(sc)
    shock_rows.append({"shock_bp": bp, **{f"int_tax_{y}": round(float(r["interest_tax"][y - 2027]), 1)
                                          for y in [2027, 2029, 2031, 2036]},
                       **{f"consol_int_tax_{y}": round(float(r["consol_interest_tax"][y - 2027]), 1)
                          for y in [2027, 2029, 2031, 2036]},
                       "debt_gdp_2036": round(float(r["debt_gdp"][9]), 1)})

# ---------------------------------------------------------------- steady-state grid
y10s = np.arange(1.5, 6.01, 0.5); gs = np.arange(0.5, 4.51, 0.5)
Z = steady_state_grid(y10s, gs, years=30)
fig, ax = plt.subplots(figsize=(8.5, 5.5))
from matplotlib.colors import TwoSlopeNorm
im = ax.imshow(Z, origin="lower", cmap="RdBu_r", norm=TwoSlopeNorm(203.5, 80, 450), aspect="auto")
ax.set_xticks(range(len(y10s)), [f"{v:.1f}" for v in y10s]); ax.set_yticks(range(len(gs)), [f"{v:.1f}" for v in gs])
ax.set_xlabel("Long-run 10y JGB yield, % (policy rate = 10y − 1pp)"); ax.set_ylabel("Long-run nominal GDP growth, %")
for i in range(len(gs)):
    for j in range(len(y10s)):
        ax.text(j, i, f"{Z[i,j]:.0f}", ha="center", va="center", fontsize=7.5,
                color="white" if abs(Z[i, j] - 203.5) > 110 else "#222")
ax.grid(False)
ax.set_title("Debt/GDP in 2056 (30 yrs) for constant yields & growth,\nprimary deficit 0.8% GDP. Today: 204%. Circle ≈ current market", loc="left", fontsize=11)
ax.scatter([list(y10s).index(2.5)], [list(gs).index(2.5)], marker="o", s=180, facecolors="none", edgecolors="black", lw=1.5)
fig.colorbar(im, ax=ax, label="debt/GDP %"); fig.tight_layout(); fig.savefig("charts/grid.png"); plt.close(fig)

# ---------------------------------------------------------------- dump
def pack(r):
    return {k: [round(float(x), 3) for x in v] for k, v in r.items() if k != "scenario"}
out = {"scenarios": {n: {"note": r["scenario"].note, "series": pack(r)} for n, r in res.items()},
       "montecarlo": {"probabilities": probs, "quantiles_5_25_50_75_95": mc_summary},
       "rate_shocks": shock_rows,
       "grid": {"y10": y10s.tolist(), "g": gs.tolist(), "debt_gdp_2056": np.round(Z, 1).tolist()}}
json.dump(out, open("results.json", "w"), indent=1)

print("== scenario table")
for n, r in res.items():
    for y in [2027, 2031, 2036, 2046]:
        i = y - 2027
        print(f"{n[:26]:26s} {y} debt/GDP {r['debt_gdp'][i]:6.1f}  eff {r['eff_rate'][i]:4.2f}  int/tax {r['interest_tax'][i]:5.1f}  "
              f"consol/tax {r['consol_interest_tax'][i]:5.1f}  int/GDP {r['interest_gdp'][i]:4.1f}  r-g {r['r_minus_g'][i]:5.2f}  BOJ {r['boj_net_income'][i]:5.1f} cumloss {r['boj_cum_loss'][i]:5.1f}")
print("== MC"); [print(f"  {k}: {v:.1%}") for k, v in probs.items()]
print("== shocks"); [print(" ", s) for s in shock_rows]
