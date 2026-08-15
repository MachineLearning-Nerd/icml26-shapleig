# Branch audit

The original repository used `master` for the publication surface and
`orx/*` for experiment/release nodes. The final branch convention uses
`main` for the public surface and purpose-based `evidence/*` or `release/*`
names. The old tip is shown only as a pre-normalization audit anchor; commit
IDs change when the complete history is rewritten to the canonical
MachineLearning-Nerd identity.

Final remote branch set: **18 branches** — `main` plus the 17 branches below.

| Final branch | Former branch | Role |
| --- | --- | --- |
| `main` | `master` | Public documentation, current evidence entry point, and final verifier |
| `evidence/complexity-scaling` | `orx/c1-esp-empirical-scaling` | Exact-vs-polynomial complexity scaling audit |
| `evidence/complexity-baseline` | `orx/c1-independent-complexity-audit` | Frozen baseline and independent complexity contract |
| `evidence/scope-inventory` | `orx/c2-c3-exact-task-availability-audit` | Fifteen-task inventory and exact availability audit |
| `evidence/claim2-5-partial-report` | `orx/c2-c5-partial-evidence-report` | Reader-facing partial C2/C5 evidence report |
| `evidence/claim2-partial-scope` | `orx/c2-four-task-executed-subset` | Four-task executed C2 subset |
| `evidence/claim3-counterexamples` | `orx/c3-exact-data-valuation-counterexample-search` | Exact data-valuation counterexample search |
| `release/claim3-falsification` | `orx/c3-falsification-release-gate` | C3 falsification release gate |
| `evidence/claim5-task-timing` | `orx/c5-decomposed-exact-task-timing-subset` | Four-task decomposed timing subset |
| `evidence/claim5-large-timing` | `orx/c5-large-game-decomposed-timing` | Source-matched large-game timing |
| `evidence/claim5-prerequisites` | `orx/c5-per-iteration-overhead-audit` | Author runtime/data prerequisite audit |
| `release/claim3-report` | `orx/claim-3-final-release-report` | C3 final reader-facing report |
| `release/cumulative-claim-gate` | `orx/cumulative-five-claim-evidence-gate` | Cumulative five-claim evidence gate |
| `release/evaluator-package` | `orx/evaluator-release-candidate-packaging` | Evaluator-visible evidence packaging |
| `release/evaluator-claim5-gate` | `orx/evaluator-visible-c5-release-gate` | Evaluator-visible C5 gate |
| `release/frozen-baseline` | `orx/frozen-judged-baseline` | Frozen judged baseline |
| `release/candidate-report` | `orx/release-candidate-report-and-logbook` | Release candidate report and logbook |
| `release/quadrature-gate` | `orx/stable-exact-quadrature-evaluator-gate` | Stable exact-quadrature evaluator gate |

## Naming rules

- `main` is the only default/public branch.
- `evidence/*` records a scoped experiment, audit, or partial measurement.
- `release/*` records a packaging, falsification, or evaluator gate.
- No final branch uses the internal `orx/` prefix or the ambiguous `master`
  name.
- Branch content is not silently merged into one result: each branch retains
  its original experiment history, while `main` exposes the current
  evidence-qualified conclusion.

## Identity rule

All reachable commits in the final repository must use:

```text
MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>
```

`verify_final.py` checks both author and committer identity across all local
refs after the branch migration.
