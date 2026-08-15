# icml26-shapleig

Independent ICML 2026 reproduction and evidence audit for
[*ShaplEIG: Bayesian Experimental Design for Shapley Value Estimation*](https://arxiv.org/abs/2606.02247).

Paper authors: David Rundel, Fabian Fumagalli, Maximilian Muschalik, Bernd
Bischl, and Matthias Feurer.

This repository is an independent reproduction and audit. It is not the
authors' official implementation and it does not claim an affiliation with
the authors. The paper's official implementation is [`slds-lmu/shapleig`](https://github.com/slds-lmu/shapleig).

## Scientific status

The verdicts below are the outcomes of the registered contracts in
`.openresearch/artifacts/claim_*`:

| Claim | Contract tested | Current result | Evidence |
| --- | --- | --- | --- |
| C1 — closed-form complexity | Theorem 3.1 and Appendix B.4 | **VERIFIED** | [C1 evidence](CLAIM_EVIDENCE.md#claim-1--closed-form-eig-complexity) |
| C2 — paper evaluation scope | 15 tasks, 4 families, repetitions and budgets through 512 | **BLOCKED**: 4-task/2-family subset only | [C2 evidence](CLAIM_EVIDENCE.md#claim-2--fifteen-task-evaluation-scope) |
| C3 — accuracy against named baselines | Broad Figure 1 contract | **FALSIFIED** by three corrected budget-16 counterexamples | [C3 evidence](CLAIM_EVIDENCE.md#claim-3--accuracy-against-named-baselines) |
| C4 — GP acquisition ablation | Figure 3 / Appendix D.2.1 | **FALSIFIED**: GP+Uncertainty wins 4 of 5 mean-MSE budgets | [C4 evidence](CLAIM_EVIDENCE.md#claim-4--gp-acquisition-ablation) |
| C5 — per-iteration overhead | Figures 5–6 across the paper scope | **BLOCKED**: source-matched 3-task subset only | [C5 evidence](CLAIM_EVIDENCE.md#claim-5--per-iteration-computational-overhead) |

“Falsified” refers to the exact registered contract, not to every narrower
sentence in the paper. “Blocked” means that the available implementation,
inputs, or scope do not support the full contract; partial evidence is kept
visible but is not promoted to a pass.

## How each claim is produced

The fixed entry point is:

```bash
uv sync --frozen
uv run python repro/src/reproduce.py
```

The claim pipeline is deliberately auditable:

1. `docs/paper.txt` and `.openresearch/source/source_audit.md` record the
   paper anchors, quantifiers, assumptions, and source hashes.
2. Each claim has a JSON contract, a runner, raw output, a result, an
   independent checker, and a deliberately mutated negative control.
3. The result JSON is accepted only when the checker and negative control
   agree with the registered contract.
4. The evaluator-visible evidence is copied into
   `.trackio/logbook/evidence/current/` and linked from the current logbook
   page.
5. `repro/src/validate_release_candidate.py` checks the additive evidence
   package, historical-page references, UTF-8/JSON safety, and allowlist
   integrity.

The complete producer-to-evidence map is in
[`CLAIM_EVIDENCE.md`](CLAIM_EVIDENCE.md). The paper/data hashes and upstream
commits are in [`SOURCE_MANIFEST.md`](SOURCE_MANIFEST.md).

## Branches

`main` is the public documentation and verifier surface. The original
`master` and `orx/*` experiment branches are preserved as history but are
normalized into purpose-based `evidence/*` and `release/*` names. The exact
mapping and role of every branch is recorded in
[`BRANCH_AUDIT.md`](BRANCH_AUDIT.md).

## Repository layout

| Path | Purpose |
| --- | --- |
| `repro/src/` | Reproduction runners, claim contracts, checkers, and data fetchers |
| `repro/tests/` | Focused mathematical, contract, negative-control, and data-integrity tests |
| `.openresearch/artifacts/claim_1` … `claim_5` | Machine-readable contracts, raw evidence, results, and checkers |
| `.trackio/logbook/pages/current-verification/page.md` | Evaluator-visible current evidence page |
| `outputs/real_application/` | Retained one-task ImageNet/ViT-9 benchmark and statistics |
| `APPROACH_LEDGER.md` | Route-by-route audit of the real-application implementation |
| `CLAIM_EVIDENCE.md` | Claim-to-script-to-artifact map and boundaries |
| `SOURCE_MANIFEST.md` | Paper, upstream code, data, and environment provenance |
| `BRANCH_AUDIT.md` | Old-to-clean branch mapping and branch responsibilities |
| `CITATION.cff` | Citation metadata for this audit and the paper |
| `verify_final.py` | Fail-closed structural, identity, release-gate, and focused-test verifier |

## Reproduce and verify

For the full cumulative run, which downloads data and can take substantially
longer than the focused checks:

```bash
uv sync --frozen
uv run python repro/src/reproduce.py
```

For a fresh-clone verification of the published repository state:

```bash
uv sync --frozen
uv run python verify_final.py
```

`verify_final.py` checks the final branch surface, canonical commit identity,
paper-claim verdicts, the additive release gate, and the focused test suite.
It does not silently convert a partial result into a full reproduction and it
does not rerun the expensive cumulative experiment.

The focused tests can also be run directly:

```bash
uv run pytest -q repro/tests
```

## Reproduction boundaries

- C1 uses the paper's weighted-Hamming GP assumptions and verifies the
  closed-form route against explicit calculations, including the paper's
  maximum tested player count (`p=101`). Runtime measurements remain
  hardware-specific.
- C2's public inventory exposes six complete precomputed tasks and three
  executable tree constructors, but the full 15-task/four-family matrix is
  not available under the immutable environment contract.
- C3 is a complete, corrected 30-repetition audit of three exact public
  data-valuation tasks. It is a counterexample to the broad registered
  Figure 1 contract, not a claim to have rerun every paper task.
- C4 is the official 30-game ViT-9 ablation grid across five budgets.
- C5 retains a source-matched timing subset for the three large tree tasks;
  the author Torch/BoTorch runtime, all 15 tasks, repetitions, and full
  adaptive trajectories remain unavailable, so the full claim stays blocked.

## Citation and thanks

Please cite the paper when using this repository. Machine-readable metadata
is in [`CITATION.cff`](CITATION.cff), and a BibTeX entry is provided in
[`SOURCE_MANIFEST.md`](SOURCE_MANIFEST.md).

Thank you to David Rundel, Fabian Fumagalli, Maximilian Muschalik, Bernd
Bischl, and Matthias Feurer for the paper, the official implementation, and
the public task artifacts that made this independent reproduction and its
limitations possible. Reproductions are most useful when they make both
successful checks and blocked or contradictory claims easy to inspect.

Maintained by [MachineLearning-Nerd](https://github.com/MachineLearning-Nerd).
