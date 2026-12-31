# A tree proof of the two non-implications for Duet pair 713501167

**Authors:** Haobo Ma, Wenlin Zhang

We give a complete written proof, by labelled-tree extension, of the negative answers to Carlo Perassi's question in Open problems, “Eight open items from the census of pairs”, row 713501167 [posing]. Carlo Perassi's public formalization with the Claude Opus 5.6 assistant, dated 28 December 2026, credits this countermodel to the present authors and proves the same conclusions with finite extensions in place of the tree [infinite]. The two laws in that row admit one countably infinite model in which both proposed identities fail, although both hold in every finite model. In the constructed model the second operation is cancellative on both sides, equality in (4704) holds exactly when y = z, and the second goal fails at every pair of inputs. The proof extends partial injections on mated vertices by adjoining labelled trees.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25820011](https://doi.org/10.5281/zenodo.25820011)
- Concept DOI: [https://doi.org/10.5281/zenodo.25820010](https://doi.org/10.5281/zenodo.25820010)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [perassi-duet-713501167-countable-countermodel](https://mathesis-omega-research.apps.chrono-ai.fun/papers/perassi-duet-713501167-countable-countermodel?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A tree proof of the two non-implications for Duet pair 713501167. Mathesis, version 1. https://doi.org/10.5281/zenodo.25820011

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/carlok/duet/blob/e2eeaabeb9a2abd74540ffd92fe1e8afb30dc0ca/lean/Settled/Infinite713501167.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/carlok/duet/blob/e2eeaabeb9a2abd74540ffd92fe1e8afb30dc0ca/lean/Settled/Infinite713501167.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
