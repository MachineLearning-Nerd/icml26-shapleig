# Claim-to-evidence map

This file answers three questions for every paper claim: what exact contract
was tested, which code produced the result, and which committed artifacts let
another reader audit it. A result is never promoted beyond the scope of its
contract.

## Evidence flow

```text
paper source + hash
        ↓
claim contract + assumptions
        ↓
runner → raw data/result JSON
        ↓
independent checker + negative control
        ↓
evaluator-visible logbook + release gate
```

The fixed cumulative command is
`uv sync --frozen && uv run python repro/src/reproduce.py`.

## Claim 1 — closed-form EIG complexity

**Paper contract.** Theorem 3.1 gives `O(p^4 + t^3)` for one candidate under
the weighted-Hamming GP and Gaussian-noise assumptions. Appendix B.4 adds the
candidate-set term `O(|W| t^2)`; the naive route is `O(4^p t)`.

**Producer and checks.**

- Contract: `.openresearch/artifacts/claim_1/claim_contract.json`
- Mathematical implementation: `repro/src/complexity.py`
- Runner: `repro/src/run_complexity_claim.py`
- Independent verifier: `repro/src/verify_claim1_complexity.py`
- Focused tests: `repro/tests/test_complexity.py`
- Evaluator-visible derivation and raw evidence:
  `.trackio/logbook/evidence/current/claim_1/`

**Observed result.** The efficient and explicit routes agree over 21
deterministic comparisons at `p=3..9`; the evaluator-visible copy reports a
maximum absolute error of `7.44329042845493e-11`, while the root formal result
artifact records `4.540865461422072e-10`. Both are below the registered
`1e-7` tolerance. The efficient route reaches `p=101` without a `2^p` object;
the dominant operation-count slope is `3.9701514300056995`; and a 0.1%
mutation is rejected. Result: **VERIFIED**, with the limitation that
empirical runtime is hardware-specific and does not itself prove an
asymptotic bound.

## Claim 2 — fifteen-task evaluation scope

**Paper contract.** Table 1 and Section 5.1 require 15 exact tasks across four
families, the stated repetitions, and budgets through 512 (or coalition
exhaustion where applicable).

**Producer and checks.**

- Scope inventory: `repro/src/run_scope_audit.py`
- Partial executed subset: `repro/src/run_claim2_partial_scope.py`
- Contracts: `repro/src/scope_contract.py` and
  `.openresearch/artifacts/claim_2/claim_contract.json`
- Verifiers: `repro/src/verify_claim23_scope.py` and
  `repro/src/verify_claim2_partial_scope.py`
- Focused tests: `repro/tests/test_scope_contract.py` and
  `repro/tests/test_claim2_partial_contract.py`
- Inventory/result: `.openresearch/artifacts/claim_2/`

**Observed result.** The public manifest has six complete precomputed tasks
and three executable tree constructors. The retained executed subset covers
four exact tasks in two families, 30 games per task, and budgets 16/24/32/48/64
(600 rows). Six exact task inputs are blocked, including TabPFN and YAHPO
inputs. Result: **BLOCKED** for the full claim. The four-task subset is not
presented as a verified reproduction of the 15-task claim.

## Claim 3 — accuracy against named baselines

**Paper contract.** The registered broad Figure 1 contract says ShaplEIG has
lower realized MSE than KernelSHAP, LeverageSHAP, Permutation Sampling, and
RegressionMSR across the paper task/budget matrix. A robust named-baseline
win on an exact paper task is a falsifying counterexample.

**Producer and checks.**

- Contract and implementation: `repro/src/claim3_dv_contract.py`
- Runner: `repro/src/run_claim3_dv_audit.py`
- Independent verifier: `repro/src/verify_claim3_dv.py`
- Focused tests: `repro/tests/test_claim3_dv_contract.py`
- Raw 2,250-row grid, source manifest, statistics, result, checker, and
  negative control: `.openresearch/artifacts/claim_3/`

**Observed result.** The audit uses three exact public 10-player
data-valuation tasks, 30 matched repetitions, budgets 16/24/32/48/64, and 60
registered comparisons with paired bootstrap, one-sided Wilcoxon, and Holm
correction. At budget 16, RegressionMSR is better than ShaplEIG on all three
tasks:

| Task | ShaplEIG mean MSE | RegressionMSR mean MSE | Ratio (95% CI) | Holm-adjusted p |
| --- | ---: | ---: | ---: | ---: |
| Bike Sharing / RF | 0.010953 | 0.005481 | 1.837 [1.489, 2.257] | 0.000471344 |
| Bike Sharing / GB | 0.011583 | 0.006439 | 1.655 [1.384, 1.978] | 0.000603151 |
| California Housing / GB | 0.009047 | 0.004335 | 1.967 [1.623, 2.359] | 0.000035763 |

Result: **FALSIFIED** for the broad registered contract. The paper allows
short-interval exceptions in its prose, so this result is not a claim that
every narrower statement is false.

## Claim 4 — GP acquisition ablation

**Paper contract.** Appendix D.2.1/Figure 3 compares EIG acquisition with
GP+Random, GP+LeverageSHAP, and GP+Uncertainty on the official GP-surrogate
ablation grid.

**Producer and checks.**

- Contract: `repro/src/claim4_contract.py`
- Runner: `repro/src/run_claim4_audit.py`
- Independent verifier: `repro/src/verify_claim4_ablation.py`
- Focused tests: `repro/tests/test_claim4_contract.py`
- Raw 600-row grid, result, checker, and label-swap negative control:
  `.openresearch/artifacts/claim_4/`

**Observed result.** The grid is 30 official ViT-9 games × 5 budgets × 4
methods. GP+Uncertainty has lower arithmetic-mean MSE at budgets 16, 24, 32,
and 48; ShaplEIG is lower only at 64. Mean rank is 2.2067 for
GP+Uncertainty versus 2.2267 for ShaplEIG. Result: **FALSIFIED** under the
registered ablation contract. The label-swap control is rejected.

## Claim 5 — per-iteration computational overhead

**Paper contract.** Figures 5–6 quantify timed `gp.fit()` and vectorized EIG
blocks across all 15 tasks, budgets, repetitions, and the author runtime. The
reported upper thresholds are about 1,500 seconds for large-game refits and
30 seconds for large-game EIG.

**Producer and checks.**

- Prerequisite audit: `repro/src/run_claim5_audit.py` and
  `repro/src/verify_claim5_overhead.py`
- Partial timing: `repro/src/run_claim5_partial_timing.py` and
  `repro/src/verify_claim5_timing.py`
- Large-game timing: `repro/src/run_claim5_large_timing.py` and
  `repro/src/verify_claim5_large_timing.py`
- Contracts: `repro/src/claim5_timing_contract.py` and
  `repro/src/claim5_large_timing_contract.py`
- Focused tests: `repro/tests/test_claim5_audit.py` and
  `repro/tests/test_claim5_timing_contract.py`
- Full audit: `.openresearch/artifacts/claim_5/`
- Current source-matched subset:
  `.trackio/logbook/evidence/current/claim_5/`

**Observed result.** The current subset measures three exact large tree tasks
(`p=60,79,101`) at initial archive size and `t=512`, with one seed. The raw
maxima are 247.8247 seconds for the five-restart GP fit and 11.5843 seconds
for the 1,024-candidate EIG grid; all six measured EIG cells are below 30
seconds and all fit cells below 1,500 seconds. The full contract remains
**BLOCKED** because the author Python 3.11 runtime, Torch/GPyTorch/BoTorch
stack, manually provisioned YAHPO/TabPFN data, all 15 tasks, repetitions, and
full adaptive trajectories are not available. The source-matched NumPy/SciPy
port is explicitly not treated as equivalent runtime evidence.

## Retained one-task application evidence

The real-application package is a useful positive subset, but it is not the
full C2 contract:

- Producers: `repro/src/real_application.py`,
  `repro/src/analyze_real_results.py`, and
  `repro/src/plot_real_results.py`
- Summary: `outputs/real_application/summary.json`
- Raw/statistical outputs: `outputs/real_application/`
- Route ledger: `APPROACH_LEDGER.md`

It covers the ImageNet local-explanation ViT-9 application, 30 repetitions,
512 coalitions per game, budgets 16/24/32/48/64, and 11 methods. It is kept as
one-task evidence and does not upgrade C2 or override the registered C3/C4
results.
