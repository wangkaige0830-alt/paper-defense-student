# Verification procedures

## Find the right evidence

For the written claim cite edition + section, equation, table cell, figure panel or a unique heading and paragraph. For implementation cite relative path + function and verified line range where available. For an actual result identify run, configuration, dataset, split, row key and column. A default in source code may be overridden by a saved configuration or command line. A current checkout can differ from the historical run. Never silently prefer the most flattering source.

## Derive and explain

State the purpose, define each symbol, dimensions, index bounds, units, domain and assumptions. Derive intermediate steps, naming any identity or approximation. Check a limiting case and one small example when useful. Mark added derivations explicitly. If a proof depends on an unstated condition, show precisely where it enters. If asked for intuition first, lead with the simplest correct explanation.

## Trace one reported number

1. Pin down the cell, direction of improvement, scale, denominator, population and rounding. Inspect caption, notes, axis transformation and error bars.
2. Find the exact evaluation function and eligible records. Check join keys, duplicates, missing values, excluded runs, weights, random seeds, inverse transformations and whether compared methods share observations.
3. Independently compute from the most granular available evidence with safe arithmetic. Show formula, counts, at least one substitution and the final value. Preserve precision through aggregation. If only a rounded table exists, restrict verification to arithmetic on displayed numbers.
4. Compare with the reported value at the stated precision. Report both values, signed difference and whether rounding can explain it. Identify the first divergent step or list remaining explanations as hypotheses. Avoid claiming end-to-end reproduction from recalculating a summary.

Synthetic example: groups with 1/2 and 8/8 successes have equal-group mean 75% and pooled fraction 90%. Both are valid for different questions. A pooled 90% cannot establish 90% in each group.

## Evaluate inference

Identify the null, alternative, unit of analysis, dependence structure, test direction, significance level, uncertainty interval, effect size and multiplicity adjustment if relevant. Do not infer equivalence from non-rejection, causation from association, or significance from ranks. Check whether ablations isolate one factor and whether tuning budgets and data access are comparable.

For time series check forecast origin, observation time versus release time, history windows, target alignment, overlapping horizons, split boundaries, train-only transformations, validation choices, calibration updates and test reuse. Separate marginal, conditional, horizon-specific and simultaneous coverage. For quantiles check tail direction, ties, crossing, loss definition and calibration assumptions.

## Resolve a conflict

Give both locators and values. State separately what was claimed, what the available code would do, what demonstrably ran, and which conclusion changes. If the run cannot be tied to a revision, leave attribution open. Identify the smallest discriminating artefact or test. Never repair source files during Q&A.
