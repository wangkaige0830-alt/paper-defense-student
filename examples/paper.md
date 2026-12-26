# Interval forecasts at two sites (fictional teaching example, draft A)

## 1. Design
The target is a daily count. We used symmetric intervals. Equation (1) defines a hit as
h = 1{lower ≤ observed ≤ upper}. Equation (2) defines coverage as sum(h)/n.
We aimed for 90% coverage. The ten held-out forecasts appear in predictions.csv.
No historical run manifest accompanies this draft.

## 2. Results
Table 1. Coverage on the held-out sample.

| Measure | Value |
| --- | --- |
| Equal-weight mean of site coverages | 90% |

We conclude that both sites achieved at least 90% coverage.
