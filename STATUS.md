# Status — `icml26-shapleig`

**Last updated:** 2026-08-15

**Repository:** <https://github.com/MachineLearning-Nerd/icml26-shapleig>

**Role:** independent ICML 2026 reproduction and evidence audit

## Current verdicts

| Claim | Result | Scope boundary |
| --- | --- | --- |
| C1 — closed-form complexity | **VERIFIED** | Theorem 3.1/Appendix B.4 contract; 21 explicit checks and `p=101` execution |
| C2 — evaluation scope | **BLOCKED** | Four exact tasks, two families, budgets through 64; full 15-task contract unavailable |
| C3 — named-baseline accuracy | **FALSIFIED** | Three exact 10-player data-valuation counterexamples at budget 16 |
| C4 — GP acquisition ablation | **FALSIFIED** | GP+Uncertainty has lower mean MSE at 4 of 5 official ViT-9 budgets |
| C5 — computational overhead | **BLOCKED** | Three source-matched large tasks and one seed; author runtime/data contract incomplete |

The current evaluator-visible evidence is
[`.trackio/logbook/pages/current-verification/page.md`](.trackio/logbook/pages/current-verification/page.md).
The claim producer and artifact map is
[`CLAIM_EVIDENCE.md`](CLAIM_EVIDENCE.md).

The former `master`/`orx/*` names were historical experiment names. The
clean public branch set is documented in [`BRANCH_AUDIT.md`](BRANCH_AUDIT.md).

This repository does not claim to be the authors' official code, and no score
increase or author endorsement is implied.
