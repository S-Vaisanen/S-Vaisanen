"""
Japan fiscal sustainability model (central government + Bank of Japan).

Annual, fiscal-year model. Three blocks:

1. Debt stock by maturity bucket.  Each bucket of tenor T runs off at 1/T a year
   (exact for a steady-state ladder) and is refinanced at that year's market yield
   for the tenor.  This gives a realistic lag between market yields and the
   effective interest rate the government actually pays.

2. Bank of Japan.  BOJ holds a share of JGBs funded by bank reserves that pay the
   policy rate.  QE swapped long fixed-rate debt for overnight floating-rate
   liabilities, so on a consolidated basis Japan's debt reprices much faster
   than the headline average maturity suggests.  BOJ losses mean no remittance
   to the Treasury (losses are carried, not recapitalised).

3. Macro / fiscal.  Nominal GDP, tax revenue (elastic to nominal GDP), and a
   primary balance path, all set by scenario.

Calibration (FY2026 end-points, approx; see README for sources):
  central govt debt  1,323 tn yen  (MOF, end-Sep 2026)
  nominal GDP          650 tn yen
  general-account tax   84 tn yen
  effective rate on debt  ~0.95 %
  BOJ JGB holdings     ~510 tn yen, portfolio yield ~0.85 %
  BOJ reserves         ~470 tn yen, remunerated at policy rate (1.5 %)
"""
from __future__ import annotations

from dataclasses import dataclass, field, replace
import numpy as np

TENORS = np.array([1, 2, 5, 10, 20, 30, 40], dtype=float)
# share of gross issuance by tenor (approx. MOF FY2026 issuance plan incl. T-bills)
ISSUE_MIX = np.array([0.26, 0.15, 0.16, 0.19, 0.11, 0.10, 0.03])
ISSUE_MIX = ISSUE_MIX / ISSUE_MIX.sum()
# legacy average coupon in each bucket, end FY2026 (low: issued in the ZIRP era)
LEGACY_COUPON = np.array([1.20, 0.95, 0.75, 0.70, 0.95, 1.20, 1.00]) / 100

START_YEAR = 2026  # state at end FY2026; projections start FY2027


@dataclass
class Scenario:
    name: str
    years: int = 20
    # paths are given as dicts {year_offset: value} and linearly interpolated;
    # offset 1 = FY2027.  Values in percent.
    policy_rate: dict = field(default_factory=lambda: {1: 1.75, 3: 2.0, 20: 2.0})
    y10: dict = field(default_factory=lambda: {1: 2.8, 5: 3.0, 20: 3.0})
    # long end spread over 10y, short end spread over policy rate
    y30_spread: dict = field(default_factory=lambda: {1: 1.15, 20: 1.0})
    nominal_g: dict = field(default_factory=lambda: {1: 3.0, 4: 2.5, 20: 2.5})
    primary_bal: dict = field(default_factory=lambda: {1: -1.5, 4: -0.8, 20: -0.8})  # % GDP
    boj_purchases: dict = field(default_factory=lambda: {1: 25.0, 20: 24.0})  # tn yen / yr
    tax_elasticity: float = 1.15
    color: str = "#555"
    note: str = ""


def _path(d: dict, n: int) -> np.ndarray:
    xs = np.array(sorted(d))
    ys = np.array([d[k] for k in xs], dtype=float)
    return np.interp(np.arange(1, n + 1), xs, ys)


def curve(policy: float, y10: float, y30: float) -> np.ndarray:
    """Yield (%) for each tenor bucket from three anchors."""
    y1 = policy + 0.10
    y2 = policy + 0.25 * (y10 - policy) + 0.05
    y5 = policy + 0.60 * (y10 - policy)
    y20 = y10 + 0.70 * (y30 - y10)
    y40 = y30 + 0.15
    return np.array([y1, y2, y5, y10, y20, y30, y40])


@dataclass
class State:
    debt_buckets: np.ndarray      # tn yen per tenor
    coupons: np.ndarray           # decimal
    gdp: float
    tax: float
    boj_jgb: float
    boj_yield: float
    reserves: float
    boj_cum_loss: float = 0.0


def initial_state() -> State:
    debt = 1323.0
    # steady-state stock share ∝ issuance share × tenor
    w = ISSUE_MIX * TENORS
    buckets = debt * w / w.sum()
    return State(
        debt_buckets=buckets,
        coupons=LEGACY_COUPON.copy(),
        gdp=650.0,
        tax=84.0,
        boj_jgb=510.0,
        boj_yield=0.0085,
        reserves=470.0,
    )


BOJ_AVG_MATURITY = 7.0
BOJ_OTHER_INCOME = 1.5  # tn yen: ETFs dividends, loans, etc.


def run(sc: Scenario, st0: State | None = None, shocks: dict | None = None) -> dict:
    st = st0 or initial_state()
    n = sc.years
    pol = _path(sc.policy_rate, n) / 100
    y10 = _path(sc.y10, n) / 100
    y30 = y10 + _path(sc.y30_spread, n) / 100
    g = _path(sc.nominal_g, n) / 100
    pb = _path(sc.primary_bal, n) / 100
    buys = _path(sc.boj_purchases, n)
    if shocks:  # additive stochastic shocks (decimal), arrays length n
        pol = np.maximum(pol + shocks.get("pol", 0), -0.001)
        y10 = np.maximum(y10 + shocks.get("y10", 0), 0.0)
        y30 = np.maximum(y30 + shocks.get("y10", 0) + shocks.get("y30", 0), 0.0)
        g = g + shocks.get("g", 0)
        pb = pb + shocks.get("pb", 0)

    b = st.debt_buckets.copy()
    c = st.coupons.copy()
    gdp, tax = st.gdp, st.tax
    H, yH, R = st.boj_jgb, st.boj_yield, st.reserves
    cum_loss = st.boj_cum_loss

    out = {k: [] for k in [
        "year", "debt", "debt_gdp", "eff_rate", "interest", "interest_gdp",
        "interest_tax", "tax", "gdp", "pb_gdp", "r_minus_g", "boj_jgb", "reserves",
        "boj_net_income", "boj_cum_loss", "consol_interest", "consol_interest_tax",
        "consol_eff_rate", "y10", "y30", "policy", "g", "gross_issuance",
        "debt_tax", "market_debt", "debt_stab_pb"]}

    debt_prev = b.sum()
    for t in range(n):
        yc = curve(pol[t] * 100, y10[t] * 100, y30[t] * 100) / 100
        gdp_new = gdp * (1 + g[t])
        tax = tax * (1 + g[t]) ** sc.tax_elasticity
        gdp = gdp_new

        interest = float((b * c).sum())
        primary = pb[t] * gdp
        maturing = b / TENORS
        deficit = interest - primary
        gross = maturing.sum() + deficit
        new = gross * ISSUE_MIX
        stay = b - maturing
        nb = stay + new
        c = np.where(nb > 0, (stay * c + new * yc) / np.maximum(nb, 1e-9), yc)
        b = nb
        debt = b.sum()

        # ---- BOJ block
        H_run = H / BOJ_AVG_MATURITY
        buy_yield = float(yc[3])  # buys roughly at 10y-equivalent yield
        H_new = H - H_run + buys[t]
        yH = ((H - H_run) * yH + buys[t] * buy_yield) / max(H_new, 1e-9)
        boj_income = H * yH + BOJ_OTHER_INCOME
        boj_cost = R * pol[t]
        boj_net = boj_income - boj_cost
        R = max(R + (H_new - H), 0.0)
        H = H_new
        # BOJ carries losses forward; profits first rebuild that, then are remitted.
        if boj_net < 0:
            cum_loss += -boj_net
        else:
            cum_loss = max(cum_loss - boj_net, 0.0)
        # Consolidated (govt + BOJ) economic interest cost: BOJ income on JGBs comes
        # back to the state, reserves are paid the policy rate.
        consol = interest - boj_net

        r_eff = interest / debt_prev
        debt_prev_gdp = debt_prev / (gdp / (1 + g[t]))
        out["year"].append(START_YEAR + 1 + t)
        out["debt"].append(debt)
        out["debt_gdp"].append(100 * debt / gdp)
        out["eff_rate"].append(100 * r_eff)
        out["interest"].append(interest)
        out["interest_gdp"].append(100 * interest / gdp)
        out["interest_tax"].append(100 * interest / tax)
        out["tax"].append(tax)
        out["gdp"].append(gdp)
        out["pb_gdp"].append(100 * pb[t])
        out["r_minus_g"].append(100 * (r_eff - g[t]))
        out["boj_jgb"].append(H)
        out["reserves"].append(R)
        out["boj_net_income"].append(boj_net)
        out["boj_cum_loss"].append(cum_loss)
        out["consol_interest"].append(consol)
        out["consol_interest_tax"].append(100 * consol / tax)
        out["consol_eff_rate"].append(100 * consol / debt_prev)
        out["y10"].append(100 * y10[t])
        out["y30"].append(100 * y30[t])
        out["policy"].append(100 * pol[t])
        out["g"].append(100 * g[t])
        out["gross_issuance"].append(gross)
        out["debt_tax"].append(debt / tax)
        out["market_debt"].append(100 * (debt - H) / gdp)
        out["debt_stab_pb"].append(100 * (r_eff - g[t]) / (1 + g[t]) * debt_prev_gdp)
        debt_prev = debt
    return {k: np.array(v) for k, v in out.items()} | {"scenario": sc}


# --------------------------------------------------------------------------- scenarios
SCENARIOS = [
    Scenario(
        name="Baseline (market path)",
        color="#2a6fdb",
        note="Policy rate to ~2% terminal, 10y ~3%, nominal growth 2.5%, "
             "primary deficit narrows to 0.8% of GDP, BOJ buys ~2tn/month.",
    ),
    Scenario(
        name="Inflate it away (repression)",
        policy_rate={1: 1.5, 20: 1.5},
        y10={1: 2.6, 20: 2.6},
        y30_spread={1: 1.1, 20: 0.9},
        nominal_g={1: 3.8, 10: 3.5, 20: 3.0},
        primary_bal={1: -1.5, 5: -1.0, 20: -1.0},
        boj_purchases={1: 25, 3: 45, 20: 45},
        color="#2e9e6a",
        note="Inflation ~3%, BOJ keeps real rates deeply negative and leans on the long end "
             "(buys ~3.75tn/month). Savers pay; debt ratio falls.",
    ),
    Scenario(
        name="Slow burn (higher for longer)",
        policy_rate={1: 2.0, 4: 2.75, 20: 2.75},
        y10={1: 3.1, 4: 3.8, 20: 3.8},
        y30_spread={1: 1.2, 20: 1.1},
        nominal_g={1: 2.8, 4: 2.0, 20: 1.8},
        primary_bal={1: -2.0, 5: -1.5, 20: -1.5},
        color="#d08b1f",
        note="Term premium stays high, growth reverts to ~2% nominal, fiscal drift "
             "(defence, ageing, recurring supplementary budgets). No crisis, but r > g.",
    ),
    Scenario(
        name="Kyle Bass doom",
        policy_rate={1: 2.25, 2: 3.5, 3: 4.5, 6: 4.0, 20: 3.5},
        y10={1: 3.5, 2: 4.5, 3: 5.5, 6: 5.0, 20: 4.5},
        y30_spread={1: 1.3, 3: 1.5, 20: 1.2},
        nominal_g={1: 3.5, 2: 4.0, 3: 0.5, 4: 0.0, 6: 1.5, 20: 1.5},
        primary_bal={1: -2.5, 3: -5.0, 5: -4.0, 20: -3.0},
        boj_purchases={1: 25, 20: 0},
        color="#c8323c",
        note="Loss of confidence: yen slide forces the BOJ to hike to 4.5% to defend the "
             "currency instead of buying bonds; 10y to 5.5%; recession; deficits blow out.",
    ),
]


def by_name(name: str) -> Scenario:
    return next(s for s in SCENARIOS if s.name == name)


# --------------------------------------------------------------------------- Monte Carlo
def monte_carlo(sc: Scenario, n_sims: int = 5000, seed: int = 7) -> dict:
    """AR(1) shocks to yields, growth, primary balance; correlated.
    Shock vol (annual, decimal): 10y 0.45pp, policy 0.35pp, 30y spread 0.2pp,
    nominal growth 1.5pp (Japan nominal GDP growth s.d. ~2pp incl. 2009/2020),
    primary balance 0.8pp.  corr(g, pb)=+0.6 (automatic stabilisers),
    corr(y10, pol)=+0.7, corr(y10, g)=+0.3."""
    rng = np.random.default_rng(seed)
    n = sc.years
    names = ["y10", "pol", "y30", "g", "pb"]
    vol = np.array([0.0045, 0.0035, 0.0020, 0.015, 0.008])
    corr = np.eye(5)
    def setc(a, b, v):
        i, j = names.index(a), names.index(b); corr[i, j] = corr[j, i] = v
    setc("y10", "pol", 0.7); setc("y10", "g", 0.3); setc("pol", "g", 0.3)
    setc("g", "pb", 0.6); setc("y10", "y30", 0.3)
    L = np.linalg.cholesky(corr)
    phi = np.array([0.9, 0.9, 0.8, 0.3, 0.6])  # persistence (levels for rates)
    keys = ["debt_gdp", "interest_tax", "consol_interest_tax", "eff_rate", "interest_gdp"]
    res = {k: np.zeros((n_sims, n)) for k in keys}
    for s in range(n_sims):
        e = rng.standard_normal((n, 5)) @ L.T * vol
        x = np.zeros((n, 5))
        for t in range(n):
            x[t] = (phi * x[t - 1] if t else 0) + e[t]
        r = run(sc, shocks={k: x[:, i] for i, k in enumerate(names)})
        for k in keys:
            res[k][s] = r[k]
    res["years"] = r["year"]
    return res


# --------------------------------------------------------------------------- steady state grid
def steady_state_grid(y10s, gs, pb=-0.8, policy_spread=-1.0, years=40):
    """Debt/GDP after `years` for constant 10y yield and nominal growth."""
    Z = np.zeros((len(gs), len(y10s)))
    for i, g in enumerate(gs):
        for j, y in enumerate(y10s):
            sc = Scenario(name="grid", years=years,
                          policy_rate={1: max(y + policy_spread, 0), years: max(y + policy_spread, 0)},
                          y10={1: y, years: y}, nominal_g={1: g, years: g},
                          primary_bal={1: pb, years: pb})
            Z[i, j] = run(sc)["debt_gdp"][-1]
    return Z
