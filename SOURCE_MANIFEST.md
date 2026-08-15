# Source and provenance manifest

This audit separates paper facts, upstream code/data, and independent
reproduction code. Hashes below make the source boundary inspectable.

## Paper

| Field | Value |
| --- | --- |
| Title | *ShaplEIG: Bayesian Experimental Design for Shapley Value Estimation* |
| Authors | David Rundel; Fabian Fumagalli; Maximilian Muschalik; Bernd Bischl; Matthias Feurer |
| Identifier | [arXiv:2606.02247v1](https://arxiv.org/abs/2606.02247) |
| Retrieved source | [ar5iv HTML](https://ar5iv.labs.arxiv.org/html/2606.02247) |
| Retrieved HTML SHA-256 | `81809d39fa180bab590aa3eb2c3a0c37ac3d17df20c91ac47dc4f805c981dff1` |
| Retrieved size | 982,071 bytes |
| Local text copy | `docs/paper.txt` |
| Anchor audit | `.openresearch/source/source_audit.md` |

The claim contracts record the relevant paper anchors and repeat this source
hash. The source audit also records assumptions such as the weighted-Hamming
kernel, Gaussian noise, leverage-score initial design, and the paper's
environment contract.

## Official implementation and public data

| Source | Pinned revision or digest | Used for |
| --- | --- | --- |
| [Official ShaplEIG implementation](https://github.com/slds-lmu/shapleig) | `162ce44fe380c7c11b959fc85206b5dcdeddff58` | Source-matched Claim 5 configuration and runtime audit |
| [shapiq](https://github.com/mmschlk/shapiq) | `799cfd0f2c32f17446130247a7ac3519e68cce82` | Public task manifest and exact precomputed games |
| shapiq recursive tree manifest | Response SHA-256 `ba82cc7dad38845b6823a32ac03487a4f5e204462093de6b6d7f2663e9ee3512` | Immutable public-tree inventory |

The data-valuation source file hashes are recorded per task in
`.openresearch/artifacts/claim_3/dv10_source_manifest.json`. The full public
inventory and blocked/runnable task classification are in
`.openresearch/artifacts/claim_2/public_manifest_summary.json`.

Data fetchers are explicit and inspectable:

- `repro/src/fetch_dv10_games.py`
- `repro/src/fetch_vit9_games.py`

Downloaded data is ignored locally where appropriate; committed manifests
retain the source URL, revision, file paths, byte counts, and SHA-256 values
needed to verify it.

## Environment boundary

The reproduction lock is `pyproject.toml` plus `uv.lock` and requires Python
3.12.11. The author's source audit specifies Python 3.11.13 with Torch 2.9.1,
GPyTorch 1.14, BoTorch 0.14.0, and additional YAHPO/TabPFN inputs. Claim 5
records this mismatch as a blocker rather than silently treating the frozen
NumPy/SciPy implementation as equivalent.

## Paper citation

```bibtex
@article{rundel2026shapleig,
  title         = {ShaplEIG: Bayesian Experimental Design for Shapley Value Estimation},
  author        = {Rundel, David and Fumagalli, Fabian and Muschalik, Maximilian and Bischl, Bernd and Feurer, Matthias},
  journal       = {arXiv preprint arXiv:2606.02247},
  year          = {2026},
  doi           = {10.48550/arXiv.2606.02247},
  url           = {https://arxiv.org/abs/2606.02247}
}
```

## Attribution note

This repository is maintained by MachineLearning-Nerd as an independent
reproduction/evidence audit. It uses the paper and public artifacts for
scientific comparison and is not a replacement for the authors' official
implementation. Thank you to the authors for making the method, source
context, and public task artifacts available.
