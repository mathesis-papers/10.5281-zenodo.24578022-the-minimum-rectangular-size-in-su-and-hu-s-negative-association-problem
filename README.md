# The minimum rectangular size in Su and Hu's negative-association problem

**Authors:** Haobo Ma, Wenlin Zhang

The minimum total rectangular size left undetermined by Su and Hu in Remark 4.7 (arXiv:2609.23313v1, p. 12) is 81 for a finite law with full negative regression dependence that is not negatively associated. Below 81, every covariance test has a block of at most eight states, which cannot witness positive covariance even with zero masses. Su and Hu's Table 4.1 attains 81, and every example at this size has four nonconstant ternary marginals. Deleting the two corner atoms of Table 4.1 gives an example with 79 positive atoms, an upper bound for the separate support-size question.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24578023](https://doi.org/10.5281/zenodo.24578023)
- Concept DOI: [https://doi.org/10.5281/zenodo.24578022](https://doi.org/10.5281/zenodo.24578022)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [su-hu-2026-minimum-rectangular-size](https://mathesis-omega-research.apps.chrono-ai.fun/papers/su-hu-2026-minimum-rectangular-size?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). The minimum rectangular size in Su and Hu's negative-association problem. Mathesis, version 2. https://doi.org/10.5281/zenodo.24578023

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/1549f86b82c5c0f472980f839c8ee8a737d2e2a1/D5/S3/Analytic/Probability/FiniteNegativeRegression.lean#L929) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/1549f86b82c5c0f472980f839c8ee8a737d2e2a1/D5/S3/Analytic/Probability/FiniteNegativeRegression.lean#L929) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/1549f86b82c5c0f472980f839c8ee8a737d2e2a1/D5/S3/Analytic/Probability/FiniteNegativeRegression.lean#L929) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/1549f86b82c5c0f472980f839c8ee8a737d2e2a1/D5/S3/Analytic/Probability/FiniteNegativeRegression.lean#L929) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
