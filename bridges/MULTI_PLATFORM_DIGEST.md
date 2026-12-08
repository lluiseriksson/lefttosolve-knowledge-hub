# Multi-Platform Lean 4 & Open-Math Knowledge Digest — Cycle #29

- **Updated (UTC):** `2026-12-08T22:29:03Z`
- **Unified Hub:** Connects **Left-to-Solve**, **Prove2Me / Formalpedia**, **Palomar Registry**, **Erdős Problems (`teorth/erdosproblems`)**, and **Google DeepMind `formal-papers` / `formal-conjectures`** to all `lluiseriksson` repos.

## Live Platform Coverage Snapshot

| Platform | Scale | Snapshot / Freshness | Role for MSI / `pc-main` / `lenovo-ym` |
|---|---|---|---|
| **Left-to-Solve** | `lefttosolve.com` (see `LATEST_DIGEST.md`) | Live every 10 min | Solved proofs, disproofs & fine-grained Lean reduction gaps |
| **Prove2Me / Formalpedia** | `1,207,874` thms / `293,503` defs / `24,166,971` edges | `2026-12-08T19:45:54.888627+00:00` | Reusable Apache-2.0 lemmas, `Open` mission targets & `SKETCH_ACCEPTED` DAGs (`4235` OR missions) |
| **Palomar Registry** | `2,364` results across `1,781` projects | Live cursor API (CC0) | Peer-audited arXiv + Erdős Lean 4 formalizations (`trust=high`) |
| **Erdős Problems** | `1,221` problems (`570` open) | Live `problems.yaml` | Canonical prizes (`$25..$5000`), tags, OEIS & informal-vs-Lean deltas |
| **DeepMind PaperLib & FormalConjectures** | Cross-repo feeds | Live GitHub commits | Megatheorem interfaces & upstream formal conjecture statements |

## Recent Palomar Verified Research Papers

| Updated | Palomar ID | Trust | Matched Repos | Summary |
|---|---|---|---|---|
| `2026-12-08` | `PALOMAR-2026-12-08-000074` | `high` | `analytic-multiplicative-sieve-diophantine-geometry`, `chiral-curvature-rectification-weyl-heisenberg-sylvester-jacobi`, `jsp-001003-sums-of-products` | OEIS A229232 Conjectures 4 and 5 (Primitive Circular Permutations of Finite Fields) |
| `2026-12-08` | `PALOMAR-2026-12-08-000073` | `high` | `erdos-791-additive-2-bases`, `erdos-222-two-squares-gap-barriers`, `erdos-107-happy-ending-chirotope-barriers` | Proof of Chen's Conjecture on Additive Complements (Erdős Problem 785) |
| `2026-12-08` | `PALOMAR-2026-12-08-000072` | `high` | `erdos-222-two-squares-gap-barriers`, `erdos-687-jacobsthal-sieve-barriers`, `erdos-107-happy-ending-chirotope-barriers` | Erdős Problem 820 (Power-of-Two Upper Bound Variant) |
| `2026-12-08` | `PALOMAR-2026-12-08-000071` | `high` | `erdos-222-two-squares-gap-barriers`, `iterated-sum-product-dimension-v2`, `lattice-gauge-block-coercivity-v2` | Disproof of Fuglede's Conjecture in Dimension Two |
| `2026-12-08` | `PALOMAR-2026-12-08-000070` | `high` | `spectral-graph-extremal-geometry`, `alternating-product-free-kernels`, `biased-graph-lorentzian-wall-chasm` | Green's Open Problem 15 (3-AP-Free Lipschitz Integer Graph) |
| `2026-12-08` | `PALOMAR-2026-12-08-000069` | `high` | `discrete-integral-hardy-carleman-hilbert-opial-geometry`, `affine-subspace-exact-q8`, `choi-tensor-power-positivity-and-indecomposability` | Period lambda(k) modulo k for integer sequences with e.g.f. G(exp(x) - 1): conjecture |
| `2026-12-08` | `PALOMAR-2026-12-08-000068` | `high` | `equiangular-lines-sharp-fixed-angle-families`, `number-theory-explicit-envelopes`, `erdos-36-minimum-overlap` | OEIS A394429: the map x -> A257850(x) + A257297(x) has infinitely many cycles of each |
| `2026-12-08` | `PALOMAR-2026-12-08-000067` | `high` | `erdos-19-efl-linear-colorings`, `freiman-lev-restricted-sumsets`, `green-problem-22-certified-ramsey-v2` | Green's Open Problem 25 (Upper Bound) |
| `2026-12-08` | `PALOMAR-2026-12-08-000066` | `high` | `erdos-36-minimum-overlap`, `erdos-128-one-fortieth`, `erdos-723-projective-plane-kernels` | Erdős Problem 21: exact value f(3) = 6 |
| `2026-12-08` | `PALOMAR-2026-12-08-000065` | `high` | `matrix-verification-sharp-constant-and-nonscalar`, `noncommutative-trace-operator-mean-geometry`, `ym-multiscale-rg-gap` | An upper bound of exp(O(n²/log n)) on the number of Hadamard matrices |
| `2026-12-08` | `PALOMAR-2026-12-08-000064` | `high` | `respaldo-riemann-prime-resolvent`, `row-sums-method-not-theorem-v2`, `one-amos-three-sites-v2` | OEIS A091984: under the Riemann hypothesis, the one-step gap between the li and pi or |
| `2026-12-08` | `PALOMAR-2026-12-08-000063` | `high` | `affine-subspace-quotient-l1-proj-jbs-c56`, `erdos-128-one-fortieth`, `one-amos-three-sites-v2` | Bruck loops with abelian inner mapping groups: a short proof |
| `2026-12-08` | `PALOMAR-2026-12-08-000062` | `high` | `complex-seidel-congruence-classes`, `sharp-costs-semigroups-forgotten-order-v2`, `affine-subspace-odd-half-barrier` | Kourovka problem 20.52, a partial result: /G/ - k(G) = 16 * 2^(3^r - 1) for groups of |
| `2026-12-08` | `PALOMAR-2026-12-08-000061` | `high` | `affine-subspace-even-quadratic`, `affine-subspace-closure-rigidity`, `alon-tarsi-short-cycle-cover` | Weighted directed-triangle covering: the 7/4 bound |
| `2026-12-08` | `PALOMAR-2026-12-08-000060` | `high` | `biased-graph-lorentzian-wall-chasm`, `drg-ceiling-breakers-twisted-grassmann-ricci`, `hypercube-vertex-turan-q5` | A sharp distance bound for total domination |

## Recent Prove2Me / Formalpedia Matched Theorems

| Env | Status | Theorem | Matched Repos | Title / Source |
|---|---|---|---|---|
| `0df444a` | `Open` | `GlobalTheory.T.annihilationOperator_schroe` | `graph-operator-snf-duality-v2`, `quantum-hedetniemi-operator-calculus`, `respaldo-riemann-prime-resolvent` | T: annihilation Operator schroedinger Functions doubled Pair |
| `0df444a` | `Open` | `GlobalTheory.FlagModulus.map_conj_smallerU` | `respaldo-riemann-prime-resolvent`, `unitary-gate-magic-hadamard-weighing`, `unitary-multiplicative-finite-free-info` | Flag Modulus: map conj smaller Unitary flag Unipotent haar |
| `0df444a` | `Open` | `TCS500.Atlas.TCS7314` | `affine-subspace-f4-spectral-c54`, `affine-subspace-factor1-rigidity`, `affine-subspace-closure-rigidity` | Komlós conjecture (TCS-7314) |
| `0df444a` | `Open` | `GlobalTheory.T.herm_skew_adapted_local_mod` | `respaldo-riemann-prime-resolvent`, `erdos-222-two-squares-gap-barriers`, `jsp-000661-local-independence` | T: herm skew adapted local model two |
| `0df444a` | `Open` | `GlobalTheory.SplitOnto.exists_of_local` | `respaldo-riemann-prime-resolvent`, `jsp-000661-local-independence`, `split-graph-2pebbling` | Split Onto: exists of local |
| `0df444a` | `Open` | `GlobalTheory.T.unitaryIdempotentCut_mem_fo` | `nonabelian-fourier-coxeter-ricci`, `respaldo-riemann-prime-resolvent`, `unitary-multiplicative-finite-free-info` | T: unitary Idempotent Cut mem fourier Jacobi bessel Group |
| `0df444a` | `Open` | `GlobalTheory.VReal.v_real` | `respaldo-riemann-prime-resolvent` | VReal: v real |
| `0df444a` | `Open` | `PositivityTheory.Sph.Tr.closeSph` | `respaldo-riemann-prime-resolvent` | Tr: close Sph |
| `0df444a` | `Open` | `GlobalTheory.RegSch.FirstTermCompare.hasIw` | `respaldo-riemann-prime-resolvent`, `ym-d4-first-zero-margin-osrp-m72-direct-1e5-su16dk-c02358-bbg0590-schuroa4` | First Term Compare: has Iw of good |
| `0df444a` | `Open` | `PositivityTheory.Rg.Rsw.L.ikSch` | `respaldo-riemann-prime-resolvent` | L: ik Sch |
| `0df444a` | `Open` | `Formalism.L2.Ker.Cd.IntegralLatticeDensity` | `respaldo-riemann-prime-resolvent`, `airr-science-index` | IO: La index finite |
| `0df444a` | `Open` | `GlobalTheory.AutGrowth.smoothing_rt_Kinf` | `respaldo-riemann-prime-resolvent` | Aut Growth: smoothing rt Kinf |
| `0df444a` | `Proved` | `GlobalTheory.doubleSum_eq_dotProduct_mapMa` | `iterated-sum-product-dimension-v2`, `alternating-product-free-kernels`, `d4-ym-global-coset-gap-sos-and-l6-isotropy` | Global Theory: double Sum eq dot Product map Matrix mul Vec |
| `0df444a` | `Proved` | `GlobalTheory.T.weilOperator_first_commutes` | `graph-operator-snf-duality-v2`, `chiral-curvature-rectification-weyl-heisenberg-sylvester-jacobi`, `heisenberg-large-davenport` | T: weil Operator first commutes heisenberg Derivative second |
| `c5ea003` | `Proved` | `Wikipedia.SzemeredisTheorem.summable_norm_` | `respaldo-riemann-prime-resolvent`, `jsp-000661-local-independence`, `nonabelian-fourier-coxeter-ricci` | Absolute summability of paired Fourier prime-local errors |
| `c5ea003` | `Proved` | `Wikipedia.SzemeredisTheorem.norm_pairedFou` | `respaldo-riemann-prime-resolvent`, `jsp-000661-local-independence`, `analytic-multiplicative-sieve-diophantine-geometry` | Prime-square comparison of arithmetic and zeta local factors |
| `0df444a` | `Proved` | `GlobalTheory.SliceTarget.pA_giA` | `respaldo-riemann-prime-resolvent`, `perron-coupled-slice-vacuum-v2`, `analytic-slice-partition-rank-separations-finite-fields` | Slice Target: p A gi A |
| `0df444a` | `Proved` | `GlobalTheory.FrameAt.mem_congGrp` | `frame-erasure-grassmannian-geometry`, `harmonic-uncertainty-frame-geometry`, `respaldo-riemann-prime-resolvent` | Frame At: mem cong Grp |

## DeepMind `formal-papers` Recent Activity

- `2026-12-08T20:49:21` (`2ec1cade71`): Clarify paper-wide and per-declaration axiom evidence (#10)
- `2026-12-08T20:48:55` (`b07227148b`): scripts: parse on Python 3.10/3.11; fix DOI fallback URL (#5)
- `2026-12-08T20:48:16` (`df5466c191`): ci: switch to 96-core runner, unify cache fetcher (--lazy/--strict), and simplify CI (#37)
- `2026-12-08T14:58:53` (`658b2fbcb5`): Filter unused PaperLib modules, clarify README accuracy notes, and harden CI/audit checks
- `2026-12-07T07:17:15` (`e40841e338`): check_annotations: sparse-checkout fallback fails silently on git < 2.45 (#6)
