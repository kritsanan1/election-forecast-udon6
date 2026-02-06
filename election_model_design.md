# Election Forecasting Model: Udon Thani District 6 (2026)

## 1. Methodology: Weighted Probabilistic Model
The forecast will be based on a combination of historical data, candidate strength, and current political trends.

### Factors:
1. **Historical Baseline (H)**: The 2023 vote share for each party/candidate.
2. **Incumbency Factor (I)**: A bonus for the sitting MP (Adisak).
3. **Party Switching Factor (S)**: A penalty or bonus for changing parties. In this case, moving from Thai Sang Thai to Bhumjaithai may carry a penalty among pro-democracy voters.
4. **Party Momentum (M)**:
   - **People's Party (PP)**: High momentum (+15% trend).
   - **Pheu Thai (PT)**: Stable but facing competition (+5% trend).
   - **Bhumjaithai (BJT)**: Resource-heavy but party brand is less popular in Udon Thani (+2% trend).
5. **Swing Factor (Z)**: Undecided voters and new voters (estimated 10-15%).

## 2. Candidate Data Points
| Candidate | Party | 2023 Base (%) | Incumbent? | Party Switch? |
|-----------|-------|---------------|------------|---------------|
| Prachachat | PT | 28.12 | No | No |
| Sorasich | PP | 27.22 | No | No |
| Adisak | BJT | 34.10 | Yes | Yes (TST -> BJT) |

## 3. Calculation Logic
`Score = (Base * M) + (Incumbent_Bonus) - (Switch_Penalty) + (Swing_Allocation)`

## 4. Simulation
We will run a Monte Carlo simulation (1,000 iterations) to account for the uncertainty in the swing factor and momentum.
