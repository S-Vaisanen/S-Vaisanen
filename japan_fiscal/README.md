# Japan fiscal sustainability model — and the Kyle Bass test

*As of 18 December 2026. The BOJ raised its policy rate to 1.50% today, the highest since 1995. The 10-year JGB yield is about 2.7%; it peaked at 3.06% in September, the highest since 1996. The 30-year yield set an all-time record of about 4.24% in October. USD/JPY is about 161.*

## Bottom line

1. **The arithmetic is not in crisis yet, and on today's market path the debt ratio is roughly stable.** Nominal GDP growth (about 2.5–3%) is still well above the effective rate the government pays on its debt (about 1%). That gap closes slowly because the average maturity of JGBs is about 9 years. On the market-implied path, debt/GDP stays roughly flat at about 195–205% for two decades. Interest rises from about 15% of tax revenue to about 25% by 2032 and about 40% by 2046.
2. **Bass's mechanism is visibly in motion, but his outcome is not.** Rates are up, the yen is weak, and the buyer base is shifting from the BOJ to price-sensitive investors. Those were his signposts. But the fiscal ratios have *improved*, because inflation has raised tax revenue faster than it has raised interest costs.
3. **The real risk is the slow burn, not a sudden crash.** The model's tipping point is simple: **sustained 10-year yields above nominal growth with a ~1% primary deficit.** Today 10y ≈ 2.7% and nominal growth ≈ 2.8%, so the market is sitting almost exactly on the breakeven line (see the grid chart). Three changes would put debt on an upward path from the early 2030s without any panic:
   - a 10y yield of about 3.8%
   - nominal growth of about 2%
   - continued supplementary budgets
4. **The BOJ's balance sheet is the overlooked accelerant.** QE turned about ¥470tn of long fixed-rate JGBs into overnight bank reserves that pay the policy rate. On a consolidated government-plus-BOJ basis, a +300bp rate shock lifts interest from 17% to 32% of tax revenue **in the first year**. On the Treasury's books alone, the effect takes about 7 years to show. In the doom scenario, cumulative BOJ losses reach about ¥39tn, roughly 3× its capital and provisions (~¥13tn).
5. **If Japan "fails", it fails through inflation and the yen, not default.** The 2026 policy mix is closer to that path than to a JGB crash: a real policy rate of about −1.5% with ~3% core inflation, a BOJ that paused its taper, and fiscal expansion under Takaichi. That makes Bass's *yen* call look better than his *JGB-default* call.

## The model (`model.py`)

The model runs annually from FY2027 to FY2046 and starts from end-FY2026 stocks. It has three blocks.

| Block | What it does | Key calibration (approx.) |
|---|---|---|
| **Debt by maturity** | Seven tenor buckets (1y–40y). Each bucket runs off at 1/T a year and is refinanced at that year's yield for the tenor. Deficit plus maturities equals gross issuance, split by the MOF issuance mix. | Central-government debt ¥1,323tn (MOF, end-Sep 2026); legacy coupons 0.7–1.2%; effective rate ≈ 0.95% |
| **BOJ** | JGB holdings run off at 1/7 a year plus scheduled purchases. Reserves shrink with holdings and are paid the policy rate. Losses are carried forward. The consolidated interest cost is government interest minus BOJ net income. | Holdings ≈ ¥510tn at a portfolio yield ≈ 0.85%; reserves ≈ ¥470tn; purchases ¥2tn/month from Apr 2027 (BOJ, June 2026) |
| **Macro/fiscal** | Nominal GDP, tax revenue (elasticity 1.15 to nominal GDP) and the primary balance follow each scenario's path. | GDP ¥650tn; general-account tax ¥84tn |

The yield curve is built from the policy rate, the 10y yield and the 30y spread. The 1y, 2y, 5y, 20y and 40y points are interpolated from those three anchors.

Run `python3 analysis.py` to regenerate `charts/*.png` and `results.json`. It needs numpy and matplotlib.

### Scenarios

| Scenario | Policy / 10y | Nominal growth | Primary balance | BOJ |
|---|---|---|---|---|
| **Baseline (market path)** | 1.75→2.0% / 2.8→3.0% | 3.0→2.5% | −1.5→−0.8% GDP | ¥2tn/month |
| **Inflate it away** | 1.5% / 2.6% (capped) | 3.8→3.0% | −1.0% | ramps to ~¥3.75tn/month |
| **Slow burn** | 2.75% / 3.8% | 2.8→1.8% | −2.0→−1.5% | ¥2tn/month |
| **Kyle Bass doom** | 4.5% / 5.5% peak | 4% then a recession (0%), then 1.5% | −5→−3% | stops buying to defend the yen |

### Results

| | 2027 | 2031 | 2036 | 2046 |
|---|---|---|---|---|
| **Debt/GDP %** — baseline | 201 | 196 | 195 | 204 |
| — inflate away | 200 | 186 | 176 | 170 |
| — slow burn | 202 | 204 | 215 | 261 |
| — **Bass doom** | 201 | 223 | 263 | **380** |
| **Interest / tax revenue %** — baseline | 15 | 24 | 31 | 40 |
| — inflate away | 15 | 21 | 25 | 29 |
| — slow burn | 15 | 28 | 42 | 65 |
| — **Bass doom** | 15 | 41 | 68 | **120** |

![scenarios](charts/scenarios.png)

**r − g turns positive** in 2040 in the baseline, 2032 in the slow burn and 2029 in the doom scenario. It never turns positive in the inflate-away scenario.

### Monte Carlo around the baseline

The simulation runs 4,000 paths with correlated AR(1) shocks to yields, growth and the primary balance. The 10y yield has a volatility of 0.45pp and nominal growth 1.5pp.

| Outcome | Probability |
|---|---|
| Debt/GDP higher in 2036 than today | 29% |
| Debt/GDP higher in 2046 than today | 52% |
| Debt/GDP above 250% at any point by 2046 | 5% |
| Interest above 50% of tax by 2036 | <1% |
| Interest above 50% of tax by 2046 | 20% |

Median debt/GDP in 2046 is 205% (5–95% range: 167–250%).

![mc](charts/montecarlo.png)

The fan has no feedback from debt to yields, so the tails are too thin for a true confidence crisis. Doom is a regime change, not a 2-sigma draw. That is why it is a separate scenario.

### Rate-shock sensitivity

The shock is a permanent parallel shift to the policy rate and the 10y yield on top of the baseline.

| Shock | Interest/tax 2029 | 2031 | 2036 | **Consolidated w/ BOJ, 2027** | Debt/GDP 2036 |
|---|---|---|---|---|---|
| 0 | 20% | 24% | 31% | 17% | 195% |
| +100bp | 23% | 29% | 40% | 22% | 201% |
| +200bp | 26% | 34% | 50% | 27% | 208% |
| +300bp | 29% | 39% | 61% | **32%** | 215% |

### The breakeven map

![grid](charts/grid.png)

The map shows debt/GDP after 30 years for constant 10y yields and nominal growth, with a 0.8% primary deficit. The white diagonal is the stability line. It sits at roughly **10y yield ≈ nominal growth**, and today's market is on it.

![boj](charts/boj.png)

## Kyle Bass's thesis, scored against December 2026

Bass's case, made publicly from about 2010 to 2013 (Fortune 2010, FT 2013), had five parts:

1. Debt is so large relative to tax revenue (≈ 16–20×) that each 1pp on the *average* rate consumes about 16–20% of revenue.
2. Demographics would turn households from savers into dissavers, eroding domestic absorption of JGBs.
3. Once rates rose, the BOJ would be forced to monetise.
4. The result would be loss of control of both rates and the currency.
5. This would happen "within a couple of years".

| Signpost | Status Dec 2026 | Verdict |
|---|---|---|
| JGB yields break out | 10y 3.06% peak (highest since 1996), 30y record 4.24%, weak auctions (wide tails, low bid-to-cover) | **Playing out** |
| Yen weakness | ~161/USD, at the intervention zone | **Playing out** (weak, but not collapsing) |
| Interest consumes revenue | Interest ≈ 13–15% of tax. Tax revenue at a 6th straight record (FY2025). The headline "¥36.6tn debt service" for FY2027 uses a 3.8% assumed rate and includes 60-year-rule redemptions, which are accounting, not cost. | **Not yet.** The model says ~25% around 2032 on the baseline. |
| Debt ratio spirals | Debt/GDP is *falling*: general government down from ~260% (2020) to ~230%; central ≈ 204% | **Opposite** |
| Domestic funding dries up | Current-account surplus persists on primary income. Japan is still a large net creditor. But marginal buyers (BOJ, lifers) have stepped back from the long end, so the term premium has risen. | **Partial** |
| BOJ forced to monetise | BOJ is hiking and running QT, but it paused the taper from Apr 2027 and keeps a yield-spike backstop. The real policy rate is about −1.5%. | **Soft version.** Repression, not money printing. |
| Loss of control within ~2 years | Predicted 2010–13; 13+ years later the 10y yield is 2.7% | **Timing was wrong** |

**Assessment.** Bass identified the right *vulnerability*: a huge debt stock whose cost is hostage to rates once deflation ends. Deflation has ended. But he underestimated three shock absorbers:

- **Long maturity.** Rate rises take ~9 years to pass through the Treasury's debt stock.
- **Inflation.** It lifts the revenue base immediately; nominal growth has outrun the effective rate since 2022.
- **Policy choice.** The authorities keep choosing currency weakness and negative real rates over a bond crash.

What is "playing out" is the softer endgame: savers are being taxed through inflation and the yen rather than through default.

The doom scenario is still reachable. It requires the BOJ to face a **yen-vs-JGB dilemma**: inflation and a sliding currency force hikes just as a term-premium shock hits, so it cannot cap yields. Combined with a recession and widening deficits, that pushes interest above all tax revenue by the early 2040s and debt/GDP to about 380%.

**Tripwires to watch:**
- The 10y yield staying more than 1pp above nominal GDP growth.
- USD/JPY above about 170 *while* the 10y is above about 3.5%. That is the dilemma zone.
- 30y auctions repeatedly tailing with bid-to-cover below 3.
- Interest above 25% of tax revenue.
- Supplementary budgets that push new issuance above ¥40tn a year.
- The current account turning negative.

## Limitations

- The model covers the central government only. It ignores local government (net positive) and the social-security funds. Gross general-government debt is ≈ 230% of GDP; net debt is ≈ 130% (IMF). The FX reserves (~$1.2tn) and GPIF would be buffers in a yen crisis: selling USD to defend the yen books yen gains.
- Yields are exogenous. There is no debt-to-yield feedback, no endogenous growth response and no explicit FX block.
- The BOJ block is stylised. Reserve tiering and ETF dividends are lumped into ¥1.5tn of "other income". The policy rate is paid on all reserves. Remittances are not fed back into the deficit.
- The calibration is approximate (legacy coupons, issuance mix, BOJ portfolio yield). The FY2027 primary balance is uncertain given supplementary budgets.

## Sources

- [BOJ raises to 1.5%, Dec 18 2026 (Babypips)](https://www.babypips.com/news/headline-boj-hiked-150-ueda-mum-future-tightening-2026-12-18), [Seoul Economic Daily](https://en.sedaily.com/world/2026/12/18/bank-of-japan-lifts-rate-to-15-percent-third-hike-in-a-year)
- [10y JGB at 3.055%, highest since 1996 (CNBC, Sep 2026)](https://www.cnbc.com/2026/09/24/japan-jgb-bond-yield-treasurys.html); [10y ~2.7%, USD/JPY ~161 (FinScans, Dec 17)](https://finscans.com/news/2026/12/17/usdjpy-slips-to-16155-as-10-year-jgb-yield-climbs-12-basis); [Trading Economics](https://tradingeconomics.com/japan/government-bond-yield)
- [30y JGB record 4.235% (Oct 2026)](https://boboozquant.com/japan-bond-yields-2026-30-year-jgb/); [MOF 30y auction Aug 2026](https://www.mof.go.jp/english/policy/jgbs/auction/calendar/eresul/eresul20260806.htm)
- [MOF JGB Newsletter Nov 2026 — debt outstanding](https://www.mof.go.jp/english//policy/jgbs/publication/newsletter/jgb2026_11e.pdf); [MOF Public Finance Fact Sheet 2026](https://www.mof.go.jp/english/policy/budget/budget/fy2026/02.pdf)
- [FY2027 request: 3.8% assumed rate, ¥36.6tn debt service (nippon.com)](https://www.nippon.com/en/news/yjj2026082500936/japan-eyes-record-36-t-yen-for-debt-servicing-costs.html)
- [BOJ JGB purchase plan, June 2026](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2026/k260616b.pdf); [taper pause from Apr 2027](https://investinglive.com/centralbank/boj-hikes-to-1-pauses-bond-taper-from-april-2027-and-flags-inflation-overshoot-risk-20260616/); [BOJ holdings ~¥518tn](https://kabutrack.com/en/strategy/2026/09/26/boj-jgb-holdings-20260918/)
- [IMF Article IV 2026](https://www.imf.org/-/media/files/publications/cr/2026/english/1jpnea2026001.pdf); [SMBC Nikko nominal GDP forecast](https://www.smbcnikko.co.jp/en/news/2026/pdf/260820_01e.pdf); [NRI on ¥40tn issuance](https://www.nri.com/en/media/column/nri_finsights/20261202.html)
- [Tokyo core CPI 2.9%, Nov 2026](https://www.thestar.com.my/business/2026/11/27/core-inflation-in-tokyo-hits-16-month-high-bolsters-case-for-boj-hike); [FY2025 record tax revenue](https://news.bgov.com/daily-tax-report-international/japans-tax-revenue-rose-to-another-record-in-latest-fiscal-year)
- Bass: [Fortune 2010](https://fortune.com/2010/10/13/betting-on-a-japanese-default), [FT via investingLive 2013](https://investinglive.com/news/!/financial-times-kyle-bass-bets-on-full-blown-japan-crisis-20130521/), [Bloomberg Jul 2025](https://www.bloomberg.com/news/videos/2025-07-21/bass-says-beware-of-the-japanese-yen-video?srnd=phx-markets)
