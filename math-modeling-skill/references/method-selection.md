# Method Selection

Use this before choosing or coding models.

## Required Method Card

Each candidate method must state:

- subquestion ID
- task type
- required output
- math idea
- data requirements
- strengths
- weaknesses
- baseline relationship
- expected result files
- validation metric
- robustness check
- implementation difficulty
- PoC path
- feasibility number or failure verdict

## Candidate Count

Use 2-4 candidates per subquestion. They must be meaningfully different, not cosmetic variants.

At least one candidate must be a baseline.

## PoC Rule

Every candidate needs a small real-data PoC:

- use a slice of actual cleaned data when available
- keep it short and readable
- print one result number or one failure verdict
- save under `methods/Qx/poc/`

If a PoC fails, mark the candidate rejected and archive it under `workspace/archived/Qx/`.

## Task Type Routing

| Task type | Baseline | Common main methods |
|---|---|---|
| evaluation | equal weights | entropy TOPSIS, AHP-TOPSIS, PCA evaluation, fuzzy evaluation |
| prediction | last value, mean, linear regression | ARIMA, exponential smoothing, grey prediction, random forest, boosting |
| optimization | greedy, equal allocation | LP, IP/MILP, nonlinear programming, network flow, dynamic programming |
| mechanism | simplified equation | ODE, difference equation, compartment model, conservation model |
| classification | majority/rule baseline | logistic regression, tree, random forest, SVM, clustering |
| graph-routing | direct/shortest simple route | shortest path, MST, max flow, min-cost flow, matching, VRP |
| simulation | deterministic scenario | Monte Carlo, discrete event simulation, agent simulation |

## Selection Discipline

- Prefer the simplest model that answers the subquestion and can be defended.
- Use complex or machine-learning models only when data volume, validation design, and time support them.
- Record rejected methods so they do not reappear accidentally in the paper.
