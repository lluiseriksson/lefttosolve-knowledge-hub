# Left-to-Solve → `lluiseriksson` Repository Knowledge Bridges

Updated `2026-12-03T14:10:36Z` (Cycle #1). Each entry includes the Lean 4 theorem signature and exact mathematical statement inside `enriched/problems/<id>.json`.

## Domain: `algebra_complexity_coding_info` (24 enriched items)

- **`mo-443843`** (`pending` / `disproof`, 2026-12-03) — Modules over the unipotent subalgebra as direct summands of modules over a semisimple Lie algebra
  - Repos: `lie-algebra-trainability-certificates`, `positive-grassmannian-plucker-chasm`, `grh-lean-linear-window-sharp-bounds`, `radical-turnpike-galois-barriers-and-sdp` | Detail: `enriched/problems/mo-443843.json`
  - Lean: `theorem main : ∀ (g : Type) [LieRing g] [LieAlgebra ℂ g] [FiniteDimensional ℂ g],     LieAlgebra.radical ℂ g = ⊥ → ∀ n : LieSubalgebra ℂ g, Maximal Unipotent n →     ∀ (N : Type) [`
- **`mo-230406`** (`pending` / `proof`, 2026-12-03) — Computing abelianizations of some explict finite subgroups of $GL_2(\mathbb{Z}/p^n \mathbb{Z})$
  - Repos: `det-matrix-product-verification-certificates`, `lean-transfer-matrix`, `respaldo-lean-transfer-matrix`, `respaldo-riemann-prime-resolvent` | Detail: `enriched/problems/mo-230406.json`
  - Lean: `theorem main : ∀ (p n : ℕ), p.Prime → ∀ (ε : ZMod (p ^ n))     (g : Matrix.GeneralLinearGroup (Fin 2) (ZMod (p ^ n))),     g ∈ ⁅H ε, H ε⁆ ↔       ∃ a b u : ZMod (p ^ n), (a ^ 2 - ε`
- **`mo-252263`** (`pending` / `proof`, 2026-12-03) — Is a central simple algebra necessarily cyclic if it splits after a cyclic Galois extension?
  - Repos: `det-matrix-product-verification-certificates`, `extension-complexity-nonadditivity-certificates`, `lean-transfer-matrix`, `openai-simple-polytope-diameter-certificates` | Detail: `enriched/problems/mo-252263.json`
  - Lean: `theorem main : ∀ {k : Type u} {A : Type v} {K : Type w} [Field k] [Ring A]     [Algebra k A] [FiniteDimensional k A] [IsSimpleRing A] [Algebra.IsCentral k A]     [Field K] [Algebra`
- **`oeis-a033235`** (`pending` / `proof`, 2026-12-03) — A033235: Primes of the form x^2 + 55*y^2.
  - Repos: `extensive-form-nfce-sharp-gap-and-hardness`, `respaldo-riemann-prime-resolvent`, `riemann-prime-resolvent`, `nfce-extensive-form-sharp-gap-and-support` | Detail: `enriched/problems/oeis-a033235.json`
  - Lean: `theorem main :     ∀ p : ℕ, Nat.Prime p →       ((∃ x y : ℤ, (p : ℤ) = x ^ 2 + 55 * y ^ 2) ↔ (p : ℤ) ∣ (b p - 1))`
  - **Open reduction steps remaining (2):** `oeis-a033235.R1.H1, oeis-a033235.R1.H2`
- **`mo-483589`** (`pending` / `disproof`, 2026-12-03) — Does every finite group have a small projective representation (over some ring)?
  - Repos: `monotone-splitting-cayley-geometry`, `det-matrix-product-verification-certificates`, `matrix-logdet-means-resolvent-perron`, `cartan-symmetric-space-synchronization` | Detail: `enriched/problems/mo-483589.json`
  - Lean: `theorem main :     ∃ C : ℝ, 0 < C ∧       ∀ (G : Type u) [Group G] [Finite G], 2 ≤ Nat.card G →         ∃ (R : Type u) (_ : CommRing R) (d : ℕ),           0 < d ∧ (d : ℝ) ≤ C * Rea`
- **`mo-450700`** (`pending` / `proof`, 2026-12-03) — An open problem of Hardy and Littlewood on $p$-integral means
  - Repos: `matrix-logdet-means-resolvent-perron`, `quantum-entropic-metric-geometry` | Detail: `enriched/problems/mo-450700.json`
  - Lean: `theorem main :     ∀ p : ℝ, 0 < p → p ≤ 1 →       ∃ f : ℂ → ℂ, DifferentiableOn ℂ f (Metric.ball 0 1) ∧ (f 0).im = 0 ∧         BddAbove (Set.range fun r : Set.Ico (0 : ℝ) 1 => mean`
- **`mo-224192`** (`pending` / `proof`, 2026-12-03) — Integrating a series expansion of $\mbox{frac}(x)\lfloor x\rfloor$ coming from Fourier series of sawtooth function
  - Repos: `harmonic-uncertainty-frame-geometry`, `curve-isoperimetric-csf-geometry`, `boolean-fourier-arrow-geometry`, `fourier-sqrtlog-certificates` | Detail: `enriched/problems/mo-224192.json`
  - Lean: `theorem main : ¬ (∀ t : ℝ, (∀ n : ℤ, t ≠ (n:ℝ)) →     displayed t = ∫ x in (0:ℝ)..t, Int.fract x * (⌊x⌋ : ℝ))`
- **`mo-64821`** (`pending` / `proof`, 2026-12-03) — Expectation of Gowers norm
  - Repos: `paper151-sharp-low-degree-spectral-tests`, `erdos-1033-triangle-degree-sum`, `boolean-fourier-arrow-geometry`, `coding-discrete-information-geometry` | Detail: `enriched/problems/mo-64821.json`
  - Lean: `theorem main :     ∀ k : ℕ, 1 ≤ k → k ≤ 3 →       Filter.Tendsto (fun n : ℕ => expectedGowers n k) Filter.atTop (nhds 0)`
- **`oeis-a373390`** (`pending` / `proof`, 2026-12-03) — A373390: a(n) = n for n <= 3; for n > 3, a(n) is the smallest unused positive number that is coprime to a(n-1) but has a common factor with
  - Repos: `respaldo-riemann-prime-resolvent`, `riemann-prime-resolvent`, `jordan-spin-factor-and-lie-border-rank`, `positive-grassmannian-plucker-chasm` | Detail: `enriched/problems/oeis-a373390.json`
  - Lean: `theorem main :     (∀ p : ℕ, p.Prime → 3 < p →       (∃ j, 0 < j ∧ a j = p) ∧       ∀ j, 0 < j → a j = p → ∃! i, 0 < i ∧ i < j ∧ p ∣ a i) ∧     (∀ p q : ℕ, p.Prime → q.Prime → p < `
- **`oeis-a239067`** (`pending` / `proof`, 2026-12-03) — A239067: Triangle read by rows: row n lists the smallest positive ideal symmetric multigrade of degree n, or 2n+2 zeros if none.
  - Repos: `erdos-1033-triangle-degree-sum`, `coding-discrete-information-geometry`, `coding-theory-delsarte-ml-geometry`, `curve-isoperimetric-csf-geometry` | Detail: `enriched/problems/oeis-a239067.json`
  - Lean: `theorem main :     ∀ x y : Fin 6 → ℕ, IsIdealMultigrade5 x y → IsSymmetric6 x y →       17 ≤ x 5 ∨ 17 ≤ y 5`
- **`Homogeneous.monolithicSpace_exists_nhds_generated_countable`** (`open` / `disproof`, 2026-12-02) — Conjectures around homogeneous topological spaces — monolithicSpace exists nhds generated countable
  - Repos: `hausdorff-certificates`, `point-span-tangent-absorption`, `respaldo-hausdorff-certificates`, `respaldo-point-span-tangent-absorption` | Detail: `enriched/problems/Homogeneous.monolithicSpace_exists_nhds_generated_countable.json`
  - Lean: `theorem monolithicSpace_exists_nhds_generated_countable :     ∀ (X : Type) (_ : TopologicalSpace X), T2Space X → CompactSpace X →       Nonempty X → MonolithicSpace X → ∃ x : X, (𝓝`
  - **Open reduction steps remaining (1):** `Homogeneous.monolithicSpace_exists_nhds_generated_countable.R1.H2`
- **`mo-265468`** (`open` / `disproof`, 2026-12-02) — Pointwise (Hadamard) matrix product and the rank
  - Repos: `choi-tensor-power-positivity-and-indecomposability`, `det-matrix-product-verification-certificates`, `matrix-logdet-means-resolvent-perron`, `extensive-form-nfce-sharp-gap-and-hardness` | Detail: `enriched/problems/mo-265468.json`
  - Lean: `theorem main :     ∀ (n : ℕ) (A : Matrix (Fin n) (Fin n) ℝ), Admissible A → n ^ 2 ≤ A.rank ^ 3`
- **`mo-182326`** (`open` / `disproof`, 2026-12-02) — Is $\mathbb{Z}^{\omega}$ ever the union of a chain of proper subgroups each isomorphic to $\mathbb{Z}^{\omega}$?
  - Repos: `unitary-multiplicative-finite-free-info`, `envy-free-cake5-certificates`, `envy-free-five-agent-certificates`, `finite-free-heatflow-geometry` | Detail: `enriched/problems/mo-182326.json`
  - Lean: `theorem main :     ∃ C : Set (AddSubgroup (ℕ → ℤ)),       IsChain (· ≤ ·) C ∧       (∀ H ∈ C, H ≠ ⊤ ∧ Nonempty (H ≃+ (ℕ → ℤ))) ∧       ∀ x : ℕ → ℤ, ∃ H ∈ C, x ∈ H`
- **`mo-32415`** (`open` / `proof`, 2026-12-02) — Maximal ideal that annihilates entire ring
  - Repos: `openai-simple-polytope-diameter-certificates`, `ac0-not-in-bqac0-qpoly-certificates`, `respaldo-rooted-tree-catalan-closure` | Detail: `enriched/problems/mo-32415.json`
  - Lean: `theorem main :     ∃ (R : Type) (_ : NonUnitalRing R) (M : TwoSidedIdeal R),       M ≠ ⊥ ∧       IsCoatom M ∧       AddSubgroup.closure { z : R | ∃ a b : R, z = a * b } = ⊤ ∧      `
- **`mo-102935`** (`open` / `disproof`, 2026-12-02) — A Weak Form of Borsuk's Conjecture
  - Repos: `polytope-diameter-certificates`, `coding-discrete-information-geometry`, `openai-simple-polytope-diameter-certificates`, `quantum-entropic-metric-geometry` | Detail: `enriched/problems/mo-102935.json`
  - Lean: `theorem main :     ∀ d : ℕ, 0 < d → ∀ vertices : Finset (Space d),       let P := convexHull ℝ (vertices : Set (Space d))       affineSpan ℝ P = ⊤ →         ∃ cover : Fin (facets P`
- **`mo-212368`** (`open` / `disproof`, 2026-12-02) — An algebraic strengthening of the Saturation Conjecture
  - Repos: `ternary-cap-set-growth-certificates`, `border-vp-vnp-residue-certificates`, `coding-discrete-information-geometry`, `gaussian-steering-analytic-saturation-and-chsh` | Detail: `enriched/problems/mo-212368.json`
  - Lean: `theorem main :     ∀ (R : Type) [CommRing R] [IsDomain R] [IsDiscreteValuationRing R]       [Finite (ResidueField R)]       (M : Type) [AddCommGroup M] [Module R M] [Finite M]     `
- **`opg-half-integral-flow-polynomial-values`** (`open` / `disproof`, 2026-12-02) — Half-integral flow polynomial values
  - Repos: `openai-strongly-polynomial-lp-certificates`, `polynomial-master-equations-certificates`, `complex-polynomial-szego-mahler-geometry`, `polynomial-decomposition-reconfig-certificates` | Detail: `enriched/problems/opg-half-integral-flow-polynomial-values.json`
  - Lean: `theorem main :     ∀ (V E : Type) [Fintype V] [Fintype E] (ends : E → Sym2 V),       Nonempty V →       (∀ u v : V, Relation.ReflTransGen (fun a b => ∃ e, ends e = s(a, b)) u v) → `
- **`arxiv-2007.02301`** (`open` / `proof`, 2026-12-02) — On the Erdős primitive set conjecture in function fields
  - Repos: `erdos-1033-triangle-degree-sum`, `offdiag-ramsey-multiplicity-k4-k5`, `ramsey-multiplicity-k4-k5`, `ramsey-multiplicity-k6` | Detail: `enriched/problems/arxiv-2007.02301.json`
  - Lean: `theorem main :     ∀ (F : Type u) [Field F] [Fintype F], 5 ≤ Fintype.card F →       (∀ k : ℕ, 0 < k → Summable (fun f : Layer F k => weight F f.val)) ∧       ∀ k : ℕ, 0 < k →      `
- **`mo-136929`** (`open` / `proof`, 2026-12-02) — Maximum automorphism group for a 3-connected cubic graph
  - Repos: `spectral-graph-extremal-geometry`, `graph-slepian-area-laws`, `hypercube-vertex-turan-q5`, `psd-graph-positivity-clifford-chasm` | Detail: `enriched/problems/mo-136929.json`
  - Lean: `theorem main : ∀ n : ℕ, 16 ≤ n → ∀ (G : SimpleGraph (Fin n)) [DecidableRel G.Adj],     G.IsRegularOfDegree 3 → ThreeConnected G →       (Nat.card (G ≃g G) : ℝ) < n * (2 : ℝ) ^ ((n `
- **`mo-196390`** (`open` / `proof`, 2026-12-02) — P-depletion of Siegel modular forms
  - Repos: `det-matrix-product-verification-certificates`, `extensive-form-nfce-sharp-gap-and-hardness`, `lean-transfer-matrix`, `matrix-logdet-means-resolvent-perron` | Detail: `enriched/problems/mo-196390.json`
  - Lean: `theorem main :     ∀ (N : ℕ) (hN : 0 < N) (p : ℕ) (hp : p.Prime) (hp2 : p ≠ 2) (hpN : ¬ p ∣ N) (k : ℤ) (Γ : Set Sp4Z) (hΓ : ∀ γ : Sp4Z, InPrincipal N γ → γ ∈ Γ) (F : Matrix (Fin 2)`

## Domain: `analytic_number_theory_arithmetic` (15 enriched items)

- **`mo-230406`** (`pending` / `proof`, 2026-12-03) — Computing abelianizations of some explict finite subgroups of $GL_2(\mathbb{Z}/p^n \mathbb{Z})$
  - Repos: `det-matrix-product-verification-certificates`, `lean-transfer-matrix`, `respaldo-lean-transfer-matrix`, `respaldo-riemann-prime-resolvent` | Detail: `enriched/problems/mo-230406.json`
  - Lean: `theorem main : ∀ (p n : ℕ), p.Prime → ∀ (ε : ZMod (p ^ n))     (g : Matrix.GeneralLinearGroup (Fin 2) (ZMod (p ^ n))),     g ∈ ⁅H ε, H ε⁆ ↔       ∃ a b u : ZMod (p ^ n), (a ^ 2 - ε`
- **`oeis-a070548`** (`pending` / `proof`, 2026-12-03) — A070548: a(n) = Cardinality{ k in range 1 <= k <= n such that Moebius(k) = 1 }.
  - Repos: `respaldo-riemann-prime-resolvent`, `respaldo-riemann-resolvent-programme`, `riemann-prime-resolvent`, `riemann-resolvent-programme` | Detail: `enriched/problems/oeis-a070548.json`
  - Lean: `theorem main :     Filter.Tendsto (fun n : ℕ => ((countSign 1 n : ℝ) + countSign (-1) n) / n)       Filter.atTop (nhds (6 / Real.pi ^ 2)) ∧     (RiemannHypothesis → ∀ ε : ℝ, 0 < ε `
  - **Open reduction steps remaining (3):** `oeis-a070548.R2.H1, oeis-a070548.R2.H2, oeis-a070548.R1.H2`
- **`mo-252263`** (`pending` / `proof`, 2026-12-03) — Is a central simple algebra necessarily cyclic if it splits after a cyclic Galois extension?
  - Repos: `det-matrix-product-verification-certificates`, `extension-complexity-nonadditivity-certificates`, `lean-transfer-matrix`, `openai-simple-polytope-diameter-certificates` | Detail: `enriched/problems/mo-252263.json`
  - Lean: `theorem main : ∀ {k : Type u} {A : Type v} {K : Type w} [Field k] [Ring A]     [Algebra k A] [FiniteDimensional k A] [IsSimpleRing A] [Algebra.IsCentral k A]     [Field K] [Algebra`
- **`oeis-a033235`** (`pending` / `proof`, 2026-12-03) — A033235: Primes of the form x^2 + 55*y^2.
  - Repos: `extensive-form-nfce-sharp-gap-and-hardness`, `respaldo-riemann-prime-resolvent`, `riemann-prime-resolvent`, `nfce-extensive-form-sharp-gap-and-support` | Detail: `enriched/problems/oeis-a033235.json`
  - Lean: `theorem main :     ∀ p : ℕ, Nat.Prime p →       ((∃ x y : ℤ, (p : ℤ) = x ^ 2 + 55 * y ^ 2) ↔ (p : ℤ) ∣ (b p - 1))`
  - **Open reduction steps remaining (2):** `oeis-a033235.R1.H1, oeis-a033235.R1.H2`
- **`mo-450700`** (`pending` / `proof`, 2026-12-03) — An open problem of Hardy and Littlewood on $p$-integral means
  - Repos: `matrix-logdet-means-resolvent-perron`, `quantum-entropic-metric-geometry` | Detail: `enriched/problems/mo-450700.json`
  - Lean: `theorem main :     ∀ p : ℝ, 0 < p → p ≤ 1 →       ∃ f : ℂ → ℂ, DifferentiableOn ℂ f (Metric.ball 0 1) ∧ (f 0).im = 0 ∧         BddAbove (Set.range fun r : Set.Ico (0 : ℝ) 1 => mean`
- **`mo-369186`** (`pending` / `proof`, 2026-12-03) — Zeroes of the Euler series
  - Repos: `analytic-multiplicative-sieve-diophantine-geometry`, `respaldo-riemann-prime-resolvent`, `riemann-prime-resolvent`, `ac0-not-in-bqac0-qpoly-certificates` | Detail: `enriched/problems/mo-369186.json`
  - Lean: `theorem main :     ∀ (p : ℕ) [Fact p.Prime], ∃ z : PadicComplex p, ‖z‖ ^ (p - 1) < (p : ℝ) ∧       Filter.Tendsto (fun N : ℕ => ∑ n ∈ Finset.range N,           (n.factorial : Padic`
- **`oeis-a373390`** (`pending` / `proof`, 2026-12-03) — A373390: a(n) = n for n <= 3; for n > 3, a(n) is the smallest unused positive number that is coprime to a(n-1) but has a common factor with
  - Repos: `respaldo-riemann-prime-resolvent`, `riemann-prime-resolvent`, `jordan-spin-factor-and-lie-border-rank`, `positive-grassmannian-plucker-chasm` | Detail: `enriched/problems/oeis-a373390.json`
  - Lean: `theorem main :     (∀ p : ℕ, p.Prime → 3 < p →       (∃ j, 0 < j ∧ a j = p) ∧       ∀ j, 0 < j → a j = p → ∃! i, 0 < i ∧ i < j ∧ p ∣ a i) ∧     (∀ p q : ℕ, p.Prime → q.Prime → p < `
- **`oeis-a337431`** (`pending` / `disproof`, 2026-12-03) — A337431: Numbers k such that the largest prime factor of 2^k - 1 is greater than the largest prime factor of 2^k + 1.
  - Repos: `respaldo-riemann-prime-resolvent`, `riemann-prime-resolvent`, `jordan-spin-factor-and-lie-border-rank` | Detail: `enriched/problems/oeis-a337431.json`
  - Lean: `theorem main : ∀ k : Nat, 2 ≤ k → k ≠ 109 → (member k ↔ repeats k)`
- **`oeis-a307977`** (`pending` / `proof`, 2026-12-03) — A307977: Expansion of g.f.: f'(t)/f(t), where f(t) = Sum_{p prime} t^p.
  - Repos: `respaldo-riemann-prime-resolvent`, `riemann-prime-resolvent` | Detail: `enriched/problems/oeis-a307977.json`
  - Lean: `theorem main : ∃ x ∈ Set.Ioo (-1 : ℝ) 0, primeSeries x = 0 ∧     (∀ y ∈ Set.Ioo (-1 : ℝ) 0, primeSeries y = 0 → y = x) ∧     Filter.Tendsto (fun n : ℕ => (a n : ℝ) / (a (n + 1) : ℝ`
- **`mo-212368`** (`open` / `disproof`, 2026-12-02) — An algebraic strengthening of the Saturation Conjecture
  - Repos: `ternary-cap-set-growth-certificates`, `border-vp-vnp-residue-certificates`, `coding-discrete-information-geometry`, `gaussian-steering-analytic-saturation-and-chsh` | Detail: `enriched/problems/mo-212368.json`
  - Lean: `theorem main :     ∀ (R : Type) [CommRing R] [IsDomain R] [IsDiscreteValuationRing R]       [Finite (ResidueField R)]       (M : Type) [AddCommGroup M] [Module R M] [Finite M]     `
- **`arxiv-2007.02301`** (`open` / `proof`, 2026-12-02) — On the Erdős primitive set conjecture in function fields
  - Repos: `erdos-1033-triangle-degree-sum`, `offdiag-ramsey-multiplicity-k4-k5`, `ramsey-multiplicity-k4-k5`, `ramsey-multiplicity-k6` | Detail: `enriched/problems/arxiv-2007.02301.json`
  - Lean: `theorem main :     ∀ (F : Type u) [Field F] [Fintype F], 5 ≤ Fintype.card F →       (∀ k : ℕ, 0 < k → Summable (fun f : Layer F k => weight F f.val)) ∧       ∀ k : ℕ, 0 < k →      `
- **`mo-196390`** (`open` / `proof`, 2026-12-02) — P-depletion of Siegel modular forms
  - Repos: `det-matrix-product-verification-certificates`, `extensive-form-nfce-sharp-gap-and-hardness`, `lean-transfer-matrix`, `matrix-logdet-means-resolvent-perron` | Detail: `enriched/problems/mo-196390.json`
  - Lean: `theorem main :     ∀ (N : ℕ) (hN : 0 < N) (p : ℕ) (hp : p.Prime) (hp2 : p ≠ 2) (hpN : ¬ p ∣ N) (k : ℤ) (Γ : Set Sp4Z) (hΓ : ∀ γ : Sp4Z, InPrincipal N γ → γ ∈ Γ) (F : Matrix (Fin 2)`
- **`mo-261481`** (`open` / `proof`, 2026-12-01) — Matrix with small elements and prescribed determinant
  - Repos: `det-matrix-product-verification-certificates`, `matrix-logdet-means-resolvent-perron`, `lean-transfer-matrix`, `respaldo-lean-transfer-matrix` | Detail: `enriched/problems/mo-261481.json`
  - Lean: `theorem main : ∃ C : ℝ, 0 < C ∧ ∀ p : ℕ, p.Prime → 3 ≤ p →     ∃ k : ℕ, (k : ℝ) ≤ C * Real.log p / Real.log (Real.log p) ∧       ∃ M : Matrix (Fin k) (Fin k) ℤ, (∀ i j, |M i j| ≤ 1`
- **`mo-504574`** (`open` / `proof`, 2026-12-01) — Minimal number of variables needed to parametrize $\operatorname{SL}_2(\mathbb{Z})$
  - Repos: `polynomial-master-equations-certificates`, `openai-strongly-polynomial-lp-certificates`, `analytic-multiplicative-sieve-diophantine-geometry`, `complex-polynomial-szego-mahler-geometry` | Detail: `enriched/problems/mo-504574.json`
  - Lean: `theorem main :     ∃ (k : ℕ) (f : Fin 2 → Fin 2 → MvPolynomial (Fin k) ℤ),       k < 46 ∧ Parametrizes k f`
- **`mo-257733`** (`open` / `disproof`, 2026-12-01) — Elements of finite fields with many powers of trace zero
  - Repos: `vinogradov-two-source-extractors-certificates`, `det-matrix-product-verification-certificates`, `extension-complexity-nonadditivity-certificates`, `extensive-form-nfce-sharp-gap-and-hardness` | Detail: `enriched/problems/mo-257733.json`
  - Lean: `theorem main :     ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ n : ℕ, 1 < n →       ((∃ x : GaloisField p (2 * n), x ^ (2 * (1 + p ^ n)) = 1 ∧           ∀ j < n, Algebra.trace (ZMod p) (Ga`

## Domain: `erdos_combinatorics_graphs` (6 enriched items)

- **`mo-64821`** (`pending` / `proof`, 2026-12-03) — Expectation of Gowers norm
  - Repos: `paper151-sharp-low-degree-spectral-tests`, `erdos-1033-triangle-degree-sum`, `boolean-fourier-arrow-geometry`, `coding-discrete-information-geometry` | Detail: `enriched/problems/mo-64821.json`
  - Lean: `theorem main :     ∀ k : ℕ, 1 ≤ k → k ≤ 3 →       Filter.Tendsto (fun n : ℕ => expectedGowers n k) Filter.atTop (nhds 0)`
- **`mo-212368`** (`open` / `disproof`, 2026-12-02) — An algebraic strengthening of the Saturation Conjecture
  - Repos: `ternary-cap-set-growth-certificates`, `border-vp-vnp-residue-certificates`, `coding-discrete-information-geometry`, `gaussian-steering-analytic-saturation-and-chsh` | Detail: `enriched/problems/mo-212368.json`
  - Lean: `theorem main :     ∀ (R : Type) [CommRing R] [IsDomain R] [IsDiscreteValuationRing R]       [Finite (ResidueField R)]       (M : Type) [AddCommGroup M] [Module R M] [Finite M]     `
- **`arxiv-2007.02301`** (`open` / `proof`, 2026-12-02) — On the Erdős primitive set conjecture in function fields
  - Repos: `erdos-1033-triangle-degree-sum`, `offdiag-ramsey-multiplicity-k4-k5`, `ramsey-multiplicity-k4-k5`, `ramsey-multiplicity-k6` | Detail: `enriched/problems/arxiv-2007.02301.json`
  - Lean: `theorem main :     ∀ (F : Type u) [Field F] [Fintype F], 5 ≤ Fintype.card F →       (∀ k : ℕ, 0 < k → Summable (fun f : Layer F k => weight F f.val)) ∧       ∀ k : ℕ, 0 < k →      `
- **`mo-136929`** (`open` / `proof`, 2026-12-02) — Maximum automorphism group for a 3-connected cubic graph
  - Repos: `spectral-graph-extremal-geometry`, `graph-slepian-area-laws`, `hypercube-vertex-turan-q5`, `psd-graph-positivity-clifford-chasm` | Detail: `enriched/problems/mo-136929.json`
  - Lean: `theorem main : ∀ n : ℕ, 16 ≤ n → ∀ (G : SimpleGraph (Fin n)) [DecidableRel G.Adj],     G.IsRegularOfDegree 3 → ThreeConnected G →       (Nat.card (G ≃g G) : ℝ) < n * (2 : ℝ) ^ ((n `
- **`mo-142344`** (`open` / `proof`, 2026-12-01) — Cospectrality and dimension of graphs
  - Repos: `hypercube-vertex-turan-q5`, `spectral-graph-extremal-geometry`, `det-matrix-product-verification-certificates`, `erdos-36-minimum-overlap` | Detail: `enriched/problems/mo-142344.json`
  - Lean: `theorem main : ∀ k : ℕ,     ∃ (G H : SimpleGraph (Option (Fin (k+1) × Fin 8)))       (dg : DecidableRel G.Adj) (dh : DecidableRel H.Adj),         G.Connected ∧ H.Connected ∧       `
- **`mo-202861`** (`open` / `proof`, 2026-12-01) — 3-colorings of the unit distance graph of $\Bbb R^3$
  - Repos: `spectral-graph-extremal-geometry`, `coding-discrete-information-geometry`, `convex-variational-ball-geometry`, `curve-isoperimetric-csf-geometry` | Detail: `enriched/problems/mo-202861.json`
  - Lean: `theorem main :     ∀ α β : ℝ, 0 < α → 0 < β → α ^ 2 + β ^ 2 = 1 → Transcendental ℚ α →       ∃ color : Point → Fin 3,         color (WithLp.toLp 2 ![α, 0, 0]) = 0 ∧         color (`

## Domain: `general` (2 enriched items)

- **`oeis-a282984`** (`pending` / `proof`, 2026-12-03) — A282984: Binary representation of the x-axis, from the left edge to the origin, of the n-th stage of growth of the two-dimensional cellular
  - Repos: `hypercube-edge-c6-q4`, `ternary-cap-set-growth-certificates`, `vinogradov-two-source-extractors-certificates` | Detail: `enriched/problems/oeis-a282984.json`
  - Lean: `theorem main :     (∀ n : ℕ, 34 ≤ n → (a n : ℚ) = 10001 * a (n - 4) - 10000 * a (n - 8)) ∧     (PowerSeries.mk (fun n => (a n : ℚ)) * (10000 * X ^ 8 - 10001 * X ^ 4 + 1 : PowerSeri`
  - **Open reduction steps remaining (2):** `oeis-a282984.R1.H1, oeis-a282984.R1.H2`
- **`mo-133777`** (`open` / `disproof`, 2026-12-02) — Is the equidissection spectrum closed under addition?
  - Repos: `coding-discrete-information-geometry`, `convex-variational-ball-geometry`, `quantum-entropic-metric-geometry`, `asymptotic-spectrum-geometry-certificates` | Detail: `enriched/problems/mo-133777.json`
  - Lean: `theorem main :     ∀ P : Set Plane, Nonempty (P ≃ₜ Metric.closedBall (0 : Plane) 1) →       ∀ (m n : ℕ), 0 < m → 0 < n →         HasEquidissection P m → HasEquidissection P n → Has`

## Domain: `spectral_matrix_operator_pde` (14 enriched items)

- **`mo-443843`** (`pending` / `disproof`, 2026-12-03) — Modules over the unipotent subalgebra as direct summands of modules over a semisimple Lie algebra
  - Repos: `lie-algebra-trainability-certificates`, `positive-grassmannian-plucker-chasm`, `grh-lean-linear-window-sharp-bounds`, `radical-turnpike-galois-barriers-and-sdp` | Detail: `enriched/problems/mo-443843.json`
  - Lean: `theorem main : ∀ (g : Type) [LieRing g] [LieAlgebra ℂ g] [FiniteDimensional ℂ g],     LieAlgebra.radical ℂ g = ⊥ → ∀ n : LieSubalgebra ℂ g, Maximal Unipotent n →     ∀ (N : Type) [`
- **`mo-375073`** (`pending` / `proof`, 2026-12-03) — Prove that the trace of $\alpha$ is symmetric relative to the normal line of $\alpha$ at $0$
  - Repos: `curve-isoperimetric-csf-geometry`, `differential-spectral-isoperimetric-geometry`, `cartan-symmetric-space-synchronization`, `paper151-sharp-low-degree-spectral-tests` | Detail: `enriched/problems/mo-375073.json`
  - Lean: `theorem main :     ∀ (a : ℝ), 0 < a → ∀ α : ℝ → ℂ,       (∀ s ∈ Set.Ioo (-a) a, DifferentiableAt ℝ α s ∧ DifferentiableAt ℝ (deriv α) s) →       (∀ s ∈ Set.Ioo (-a) a, ‖deriv α s‖ `
- **`mo-230406`** (`pending` / `proof`, 2026-12-03) — Computing abelianizations of some explict finite subgroups of $GL_2(\mathbb{Z}/p^n \mathbb{Z})$
  - Repos: `det-matrix-product-verification-certificates`, `lean-transfer-matrix`, `respaldo-lean-transfer-matrix`, `respaldo-riemann-prime-resolvent` | Detail: `enriched/problems/mo-230406.json`
  - Lean: `theorem main : ∀ (p n : ℕ), p.Prime → ∀ (ε : ZMod (p ^ n))     (g : Matrix.GeneralLinearGroup (Fin 2) (ZMod (p ^ n))),     g ∈ ⁅H ε, H ε⁆ ↔       ∃ a b u : ZMod (p ^ n), (a ^ 2 - ε`
- **`mo-252263`** (`pending` / `proof`, 2026-12-03) — Is a central simple algebra necessarily cyclic if it splits after a cyclic Galois extension?
  - Repos: `det-matrix-product-verification-certificates`, `extension-complexity-nonadditivity-certificates`, `lean-transfer-matrix`, `openai-simple-polytope-diameter-certificates` | Detail: `enriched/problems/mo-252263.json`
  - Lean: `theorem main : ∀ {k : Type u} {A : Type v} {K : Type w} [Field k] [Ring A]     [Algebra k A] [FiniteDimensional k A] [IsSimpleRing A] [Algebra.IsCentral k A]     [Field K] [Algebra`
- **`mo-483589`** (`pending` / `disproof`, 2026-12-03) — Does every finite group have a small projective representation (over some ring)?
  - Repos: `monotone-splitting-cayley-geometry`, `det-matrix-product-verification-certificates`, `matrix-logdet-means-resolvent-perron`, `cartan-symmetric-space-synchronization` | Detail: `enriched/problems/mo-483589.json`
  - Lean: `theorem main :     ∃ C : ℝ, 0 < C ∧       ∀ (G : Type u) [Group G] [Finite G], 2 ≤ Nat.card G →         ∃ (R : Type u) (_ : CommRing R) (d : ℕ),           0 < d ∧ (d : ℝ) ≤ C * Rea`
- **`mo-339353`** (`pending` / `disproof`, 2026-12-03) — Minimal localization need it to "diagonalize" a matrix
  - Repos: `det-matrix-product-verification-certificates`, `finite-free-otto-villani`, `free-prob-sparse-hamiltonian-certificates`, `lean-transfer-matrix` | Detail: `enriched/problems/mo-339353.json`
  - Lean: `theorem main : ∀ (n : ℕ) (A : Matrix (Fin n) (Fin n) ℤ[T;T⁻¹]), (Tmin A).Finite`
- **`mo-265468`** (`open` / `disproof`, 2026-12-02) — Pointwise (Hadamard) matrix product and the rank
  - Repos: `choi-tensor-power-positivity-and-indecomposability`, `det-matrix-product-verification-certificates`, `matrix-logdet-means-resolvent-perron`, `extensive-form-nfce-sharp-gap-and-hardness` | Detail: `enriched/problems/mo-265468.json`
  - Lean: `theorem main :     ∀ (n : ℕ) (A : Matrix (Fin n) (Fin n) ℝ), Admissible A → n ^ 2 ≤ A.rank ^ 3`
- **`mo-196390`** (`open` / `proof`, 2026-12-02) — P-depletion of Siegel modular forms
  - Repos: `det-matrix-product-verification-certificates`, `extensive-form-nfce-sharp-gap-and-hardness`, `lean-transfer-matrix`, `matrix-logdet-means-resolvent-perron` | Detail: `enriched/problems/mo-196390.json`
  - Lean: `theorem main :     ∀ (N : ℕ) (hN : 0 < N) (p : ℕ) (hp : p.Prime) (hp2 : p ≠ 2) (hpN : ¬ p ∣ N) (k : ℤ) (Γ : Set Sp4Z) (hΓ : ∀ γ : Sp4Z, InPrincipal N γ → γ ∈ Γ) (F : Matrix (Fin 2)`
- **`mo-506537`** (`open` / `proof`, 2026-12-02) — How does an automorphism of a free module scale Haar measure?
  - Repos: `vinogradov-two-source-extractors-certificates`, `det-matrix-product-verification-certificates`, `finite-free-otto-villani`, `free-prob-sparse-hamiltonian-certificates` | Detail: `enriched/problems/mo-506537.json`
  - Lean: `theorem main :     ∀ (R : Type) [CommRing R] [TopologicalSpace R] [IsTopologicalRing R]       [T2Space R] [LocallyCompactSpace R] [SecondCountableTopology R]       [MeasurableSpace`
- **`mo-173446`** (`open` / `disproof`, 2026-12-02) — Subspaces of $l_{1}$ are not Lipschitz complemented in $l_{1}$
  - Repos: `green52-cubelike-subspaces`, `ac0-not-in-bqac0-qpoly-certificates` | Detail: `enriched/problems/mo-173446.json`
  - Lean: `theorem main :     ∃ U : Submodule ℝ L1, IsClosed (U : Set L1) ∧       (∃ (Ω : Type) (_ : MeasurableSpace Ω) (μ : MeasureTheory.Measure Ω),         Nonempty ((L1 ⧸ U) ≃L[ℝ] Measure`
- **`mo-261481`** (`open` / `proof`, 2026-12-01) — Matrix with small elements and prescribed determinant
  - Repos: `det-matrix-product-verification-certificates`, `matrix-logdet-means-resolvent-perron`, `lean-transfer-matrix`, `respaldo-lean-transfer-matrix` | Detail: `enriched/problems/mo-261481.json`
  - Lean: `theorem main : ∃ C : ℝ, 0 < C ∧ ∀ p : ℕ, p.Prime → 3 ≤ p →     ∃ k : ℕ, (k : ℝ) ≤ C * Real.log p / Real.log (Real.log p) ∧       ∃ M : Matrix (Fin k) (Fin k) ℤ, (∀ i j, |M i j| ≤ 1`
- **`mo-142344`** (`open` / `proof`, 2026-12-01) — Cospectrality and dimension of graphs
  - Repos: `hypercube-vertex-turan-q5`, `spectral-graph-extremal-geometry`, `det-matrix-product-verification-certificates`, `erdos-36-minimum-overlap` | Detail: `enriched/problems/mo-142344.json`
  - Lean: `theorem main : ∀ k : ℕ,     ∃ (G H : SimpleGraph (Option (Fin (k+1) × Fin 8)))       (dg : DecidableRel G.Adj) (dh : DecidableRel H.Adj),         G.Connected ∧ H.Connected ∧       `
- **`mo-504574`** (`open` / `proof`, 2026-12-01) — Minimal number of variables needed to parametrize $\operatorname{SL}_2(\mathbb{Z})$
  - Repos: `polynomial-master-equations-certificates`, `openai-strongly-polynomial-lp-certificates`, `analytic-multiplicative-sieve-diophantine-geometry`, `complex-polynomial-szego-mahler-geometry` | Detail: `enriched/problems/mo-504574.json`
  - Lean: `theorem main :     ∃ (k : ℕ) (f : Fin 2 → Fin 2 → MvPolynomial (Fin k) ℤ),       k < 46 ∧ Parametrizes k f`
- **`mo-257733`** (`open` / `disproof`, 2026-12-01) — Elements of finite fields with many powers of trace zero
  - Repos: `vinogradov-two-source-extractors-certificates`, `det-matrix-product-verification-certificates`, `extension-complexity-nonadditivity-certificates`, `extensive-form-nfce-sharp-gap-and-hardness` | Detail: `enriched/problems/mo-257733.json`
  - Lean: `theorem main :     ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ n : ℕ, 1 < n →       ((∃ x : GaloisField p (2 * n), x ^ (2 * (1 + p ^ n)) = 1 ∧           ∀ j < n, Algebra.trace (ZMod p) (Ga`

## Domain: `yang_mills_lattice_qft` (2 enriched items)

- **`mo-443843`** (`pending` / `disproof`, 2026-12-03) — Modules over the unipotent subalgebra as direct summands of modules over a semisimple Lie algebra
  - Repos: `lie-algebra-trainability-certificates`, `positive-grassmannian-plucker-chasm`, `grh-lean-linear-window-sharp-bounds`, `radical-turnpike-galois-barriers-and-sdp` | Detail: `enriched/problems/mo-443843.json`
  - Lean: `theorem main : ∀ (g : Type) [LieRing g] [LieAlgebra ℂ g] [FiniteDimensional ℂ g],     LieAlgebra.radical ℂ g = ⊥ → ∀ n : LieSubalgebra ℂ g, Maximal Unipotent n →     ∀ (N : Type) [`
- **`mo-506537`** (`open` / `proof`, 2026-12-02) — How does an automorphism of a free module scale Haar measure?
  - Repos: `vinogradov-two-source-extractors-certificates`, `det-matrix-product-verification-certificates`, `finite-free-otto-villani`, `free-prob-sparse-hamiltonian-certificates` | Detail: `enriched/problems/mo-506537.json`
  - Lean: `theorem main :     ∀ (R : Type) [CommRing R] [TopologicalSpace R] [IsTopologicalRing R]       [T2Space R] [LocallyCompactSpace R] [SecondCountableTopology R]       [MeasurableSpace`

