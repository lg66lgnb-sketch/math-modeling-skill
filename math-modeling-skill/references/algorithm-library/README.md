# Algorithm Library Router

Use this index to decide which algorithm reference to load or write. Keep detailed algorithm notes out of `SKILL.md`.

| Problem signal | First methods to consider | Avoid |
|---|---|---|
| ranking, score, evaluation | equal weights, entropy TOPSIS, AHP, PCA evaluation | arbitrary weights without sensitivity |
| future value or trend | naive baseline, regression, ARIMA, grey prediction, boosting | deep learning on tiny data |
| allocation, schedule, route | greedy baseline, LP/IP/MILP, dynamic programming, graph algorithms | optimal value without feasible plan |
| physical process or spread | simplified mechanism, ODE/difference equation, compartment model | undefined units and parameters |
| label or segment | rule baseline, logistic/tree/random forest, clustering | supervised model without labels |
| network/path/flow | shortest path, MST, max flow, min-cost flow, matching | arbitrary edge weights |
| uncertainty or policy scenario | deterministic baseline, Monte Carlo, discrete-event simulation | hidden random assumptions |

When adding detailed algorithm notes, create one file per family and include:

- use cases
- assumptions
- formulas
- implementation hints
- validation and robustness checks
- common paper phrasing
