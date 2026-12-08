# Multi-Platform Lean 4 & Open-Math Knowledge Digest — Cycle #23

- **Updated (UTC):** `2026-12-08T18:21:46Z`
- **Unified Hub:** Connects **Left-to-Solve**, **Prove2Me / Formalpedia**, **Palomar Registry**, **Erdős Problems (`teorth/erdosproblems`)**, and **Google DeepMind `formal-papers` / `formal-conjectures`** to all `lluiseriksson` repos.

## Live Platform Coverage Snapshot

| Platform | Scale | Snapshot / Freshness | Role for MSI / `pc-main` / `lenovo-ym` |
|---|---|---|---|
| **Left-to-Solve** | `lefttosolve.com` (see `LATEST_DIGEST.md`) | Live every 10 min | Solved proofs, disproofs & fine-grained Lean reduction gaps |
| **Prove2Me / Formalpedia** | `1,206,007` thms / `293,171` defs / `24,064,434` edges | `2026-12-08T16:45:16.446800+00:00` | Reusable Apache-2.0 lemmas, `Open` mission targets & `SKETCH_ACCEPTED` DAGs (`4235` OR missions) |
| **Palomar Registry** | `2,352` results across `1,777` projects | Live cursor API (CC0) | Peer-audited arXiv + Erdős Lean 4 formalizations (`trust=high`) |
| **Erdős Problems** | `1,221` problems (`570` open) | Live `problems.yaml` | Canonical prizes (`$25..$5000`), tags, OEIS & informal-vs-Lean deltas |
| **DeepMind PaperLib & FormalConjectures** | Cross-repo feeds | Live GitHub commits | Megatheorem interfaces & upstream formal conjecture statements |

## Recent Palomar Verified Research Papers

| Updated | Palomar ID | Trust | Matched Repos | Summary |
|---|---|---|---|---|
| `2026-12-08` | `PALOMAR-2026-12-08-000062` | `high` | `npt-bound-entanglement-sharp-dimension-family`, `sharp-costs-semigroups-forgotten-order-v2`, `affine-subspace-odd-half-barrier` | Kourovka problem 20.52, a partial result: /G/ - k(G) = 16 * 2^(3^r - 1) for groups of |
| `2026-12-08` | `PALOMAR-2026-12-08-000061` | `high` | `affine-subspace-even-quadratic`, `affine-subspace-closure-rigidity`, `alon-tarsi-short-cycle-cover` | Weighted directed-triangle covering: the 7/4 bound |
| `2026-12-08` | `PALOMAR-2026-12-08-000060` | `high` | `biased-graph-lorentzian-wall-chasm`, `drg-ceiling-breakers-twisted-grassmann-ricci`, `hypercube-vertex-turan-q5` | A sharp distance bound for total domination |
| `2026-12-08` | `PALOMAR-2026-12-08-000059` | `high` | `extremal-polynomial-approximation-geometry`, `noncommutative-trace-operator-mean-geometry`, `linear-arboricity-forest-barriers` | simple stochastic games in P |
| `2026-12-08` | `PALOMAR-2026-12-08-000058` | `high` | `orthogonal-povm-born-rigidity-v2`, `erdos-101-four-collinear-barriers`, `orthogonal-spectral-fanout-memory-v2` | A spaceship of speed c/5 in the Life-like rule B37/S2378 |
| `2026-12-08` | `PALOMAR-2026-12-08-000057` | `high` | `erdos-128-one-fortieth`, `erdos-12-divisibility-barriers`, `erdos-36-minimum-overlap` | Erdős Problem 935, parts (i) and (iii), from the abc conjecture |
| `2026-12-08` | `PALOMAR-2026-12-08-000056` | `high` | `qst-resolvent-monotones-complete-convertibility`, `abundant-factoring-sharp-exponents-and-endpoint`, `affine-subspace-even-quadratic` | OEIS A000224: solved cases of Ordowski's conjecture on the number of squares mod n |
| `2026-12-08` | `PALOMAR-2026-12-08-000055` | `high` | `qst-resolvent-monotones-complete-convertibility`, `hypercube-two-parity-conjecture`, `jsp-000912-divisor-ratio-sum` | OEIS A091468: Stephan's formula for unlabeled alternating octopuses |
| `2026-12-08` | `PALOMAR-2026-12-08-000054` | `high` | `three-gap-renyi-spectrum-v2`, `covering-spectral-gap-dichotomy`, `erdos-36-minimum-overlap` | The gap-vertex number of generalized Petersen graphs |
| `2026-12-08` | `PALOMAR-2026-12-08-000053` | `high` | `hypercube-affine-statistics-infimum`, `hypercube-w4-single-edge-q5`, `affine-subspace-even-quadratic` | Universal Lower Bound for Tolerant Tverberg Numbers |
| `2026-12-08` | `PALOMAR-2026-12-08-000052` | `high` | `lonely-runner-rational-witnesses`, `grid-nogo-combinatorial-certificates-v2`, `row-sums-method-not-theorem-v2` | Lonely runner conjecture (K = 18 companion): tight-orbit lifting, prime two-layer equ |
| `2026-12-08` | `PALOMAR-2026-12-08-000051` | `high` | `paper138-pinwheel-pspace-density-gate-lifting`, `three-gap-renyi-spectrum-v2`, `hypercube-w4-single-edge-q5` | Transferring Turán densities and extremal structures to single forbidden hypergraphs |
| `2026-12-08` | `PALOMAR-2026-12-08-000050` | `high` | `erdos-36-minimum-overlap`, `erdos-911-size-ramsey-barriers`, `erdos-1033-triangle-degree-sum` | Erdős Problem 21: Erdős–Lovász lower bound (8/3)n - 3 ≤ f(n) |
| `2026-12-08` | `PALOMAR-2026-12-08-000049` | `high` | `coding-discrete-information-geometry`, `coding-theory-delsarte-ml-geometry`, `erdos-128-one-fortieth` | Random stable looptrees |
| `2026-12-08` | `PALOMAR-2026-12-08-000048` | `high` | `paper133-hadwiger-4d-polytopes-and-shadow-peeling`, `deterministic-dlp-optimal-collision-potentials-and-newton-filtering`, `optimal-cnot-hardness-certificates` | lean-hadwiger |

## Recent Prove2Me / Formalpedia Matched Theorems

| Env | Status | Theorem | Matched Repos | Title / Source |
|---|---|---|---|---|
| `c5ea003` | `Proved` | `Wikipedia.SzemeredisTheorem.summable_norm_` | `respaldo-riemann-prime-resolvent`, `jsp-000661-local-independence`, `nonabelian-fourier-coxeter-ricci` | Absolute summability of paired Fourier prime-local errors |
| `c5ea003` | `Proved` | `Wikipedia.SzemeredisTheorem.norm_pairedFou` | `respaldo-riemann-prime-resolvent`, `jsp-000661-local-independence`, `analytic-multiplicative-sieve-diophantine-geometry` | Prime-square comparison of arithmetic and zeta local factors |
| `777aaa6` | `Open` | `mme_dwz_fourth_value_surplus_witness` | `det-matrix-product-verification-certificates`, `lean-transfer-matrix`, `orth-matrix-rep-phase-transition` | DWZ fourth-power surplus certificate witness |
| `c5ea003` | `Proved` | `Wikipedia.SzemeredisTheorem.tendsto_integr` | `discrete-integral-hardy-carleman-hilbert-opial-geometry`, `nonabelian-fourier-coxeter-ricci`, `analytic-multiplicative-sieve-diophantine-geometry` | An integrable function has vanishing mass outside growing Fourier boxe |
| `c5ea003` | `Proved` | `Wikipedia.SzemeredisTheorem.sum_bernoulliA` | `iterated-sum-product-dimension-v2`, `erdos-1-sum-distinct-n9`, `erdos-1033-triangle-degree-sum` | The Bernoulli moment of selected coordinates |
| `c5ea003` | `Proved` | `Wikipedia.SzemeredisTheorem.selectedCFZCan` | `respaldo-riemann-prime-resolvent`, `analytic-multiplicative-sieve-diophantine-geometry`, `erdos-687-jacobsthal-sieve-barriers` | Small-prime arithmetic ratios invert the universal zeta factor |
| `c5ea003` | `Proved` | `Wikipedia.SzemeredisTheorem.pairedFourierP` | `alternating-product-free-kernels`, `commutator-euler-dyson-trichotomy`, `det-matrix-product-verification-certificates` | The paired Fourier local factors have an explicit Euler product |
| `c5ea003` | `Proved` | `Wikipedia.SzemeredisTheorem.norm_pairedFou` | `choi-tensor-power-positivity-and-indecomposability`, `nonabelian-fourier-coxeter-ricci`, `respaldo-riemann-prime-resolvent` | Power decay of a paired prime Fourier coefficient |
| `c5ea003` | `Proved` | `Wikipedia.SzemeredisTheorem.norm_pairedFou` | `respaldo-riemann-prime-resolvent`, `sharp-costs-semigroups-forgotten-order-v2`, `ym-d4-first-zero-margin-osrp-m72-direct-1e5-su16dk-c02358-bbg0590-schuroa4` | Prime-power decay of the paired first-order model |
| `c5ea003` | `Proved` | `Wikipedia.SzemeredisTheorem.norm_normalize` | `nonabelian-fourier-coxeter-ricci`, `respaldo-riemann-prime-resolvent`, `analytic-multiplicative-sieve-diophantine-geometry` | A small-prime zeta correction bound in a Fourier box |
| `c5ea003` | `Proved` | `Wikipedia.SzemeredisTheorem.eventually_uni` | `all-r-lorentz-kkt-hamming-turan`, `jrs-antidistinguishability-all-n`, `nonabelian-fourier-coxeter-ricci` | Uniform finite Fourier correction for all selected CFZ families |
| `c5ea003` | `Proved` | `Wikipedia.SzemeredisTheorem.eventually_uni` | `nonabelian-fourier-coxeter-ricci`, `analytic-multiplicative-sieve-diophantine-geometry`, `boolean-fourier-arrow-geometry` | Uniform finite Fourier correction at a fixed primorial cutoff |
| `c5ea003` | `Proved` | `Wikipedia.SzemeredisTheorem.cutCorrelation` | `gauge-twisted-quantum-max-cut`, `iterated-sum-product-dimension-v2`, `boolean-fourier-arrow-geometry` | Exact Bernoulli expansion of a cut correlation |
| `c5ea003` | `Proved` | `Wikipedia.SzemeredisTheorem.SmoothSieveCut` | `commutator-euler-dyson-trichotomy`, `exact-quadrature-peano-ostrowski-gruss-euler-maclaurin-geometry`, `analytic-multiplicative-sieve-diophantine-geometry` | Integrability of the finite unrestricted Euler integrand |
| `c5ea003` | `Proved` | `Wikipedia.SzemeredisTheorem.SmoothSieveCut` | `nonabelian-fourier-coxeter-ricci`, `analytic-multiplicative-sieve-diophantine-geometry`, `boolean-fourier-arrow-geometry` | Integrability of the derivative-weighted Fourier transform |
| `c5ea003` | `Proved` | `Wikipedia.SzemeredisTheorem.SmoothSieveCut` | `discrete-integral-hardy-carleman-hilbert-opial-geometry`, `nonabelian-fourier-coxeter-ricci`, `analytic-multiplicative-sieve-diophantine-geometry` | The one-pair Fourier integral equals the cutoff normalizer |
| `c5ea003` | `Proved` | `Wikipedia.SzemeredisTheorem.SmoothSieveCut` | `jsp-001003-sums-of-products`, `nonabelian-fourier-coxeter-ricci`, `analytic-multiplicative-sieve-diophantine-geometry` | Regrouping Fourier products with the zeta singular factor |
| `c5ea003` | `Proved` | `Wikipedia.SzemeredisTheorem.SmoothSieveCut` | `discrete-integral-hardy-carleman-hilbert-opial-geometry`, `nonabelian-fourier-coxeter-ricci`, `analytic-multiplicative-sieve-diophantine-geometry` | A Laplace representation of the normalizer Fourier integrand |

## DeepMind `formal-papers` Recent Activity

- `2026-12-07T07:17:15` (`e40841e338`): check_annotations: sparse-checkout fallback fails silently on git < 2.45 (#6)
- `2026-12-07T16:23:05` (`c28811be41`): docs(PaperLib): fix theorem name in DualDiscriminator module docstring (#34)
- `2026-12-07T16:27:26` (`5f21eec943`): docs(README): clarify "Expect Mistakes" refers to formalizations
- `2026-12-07T13:52:34` (`d081ab71d9`): Merge "docs(PaperLib): fix theorem name in BakerPixley module docstring (#29)" into release
- `2026-12-05T22:49:55` (`91adefe646`): Add GitHub Pages deploy workflow
