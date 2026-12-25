# The Fermat/Hesse cubic as an abelian variety in Lean 4 + Mathlib

[![verify-zero-sorry](../../actions/workflows/verify_zero_sorry.yml/badge.svg)](../../actions/workflows/verify_zero_sorry.yml)

This repository is a standalone **Lean `4.33.1` + Mathlib `v4.33.1`** development. It builds the
Fermat/Hesse cubic

$$E \;=\; \operatorname{Proj}\, K[X,Y,Z]/(X^3+Y^3+Z^3), \qquad K = \overline{\mathbb{Q}} \;(\texttt{AlgebraicClosure (ULift ℚ)}),$$

as a **group object in `Over (Spec K)`** and proves that its structure morphism is **proper** and
**smooth**, that `E` is **integral**, and that `dim E > dim Spec K`. So `E` is an explicit
**positive-dimensional abelian variety**: an elliptic curve presented as a group scheme, not just
as point-wise Weierstrass data.

```lean
theorem HesseEllipticCurve.hesse_cubic_is_abelian_variety :
    Nonempty (GrpObj hesseGX.{u}) ∧
      IsProper hesseGX.{u}.hom ∧
      Smooth hesseGX.{u}.hom ∧
      AlgebraicGeometry.IsIntegral hesseGX.{u}.left ∧
      topologicalKrullDim (Spec (.of BaseField.{u})) < topologicalKrullDim hesseGX.{u}.left
```

* identity `O = [1 : -1 : 0]`, inverse `[X : Y : Z] ↦ [Y : X : Z]`, and a complete two-formula
  bihomogeneous addition law, glued over the 3 × 3 × 2 × 3 affine charts of `E ×_K E`;
* `0` `sorry`, `0` `admit`, `0` `native_decide`, `0` user axioms. `#print axioms` reports only
  `[propext, Classical.choice, Quot.sound]` for every audited declaration (see `AxiomAudit.lean`).

## Contents

| File | Lines | What it is | Imports |
|---|---:|---|---|
| [`HesseEllipticCurve/Mo389948AbelianPushforward.lean`](HesseEllipticCurve/Mo389948AbelianPushforward.lean) | 4,459 | The full scheme-theoretic construction: the graded ring and `Proj`, charts, `K`-points, the inverse and multiplication morphisms glued from chart-wise ring maps, the associativity proof (density argument on an integral scheme), `MonObj`/`GrpObj`, `IsProper`, `Smooth` (through Mathlib's `smooth_of_grpObj`), `IsIntegral`, the dimension bound, and the `mo-389948` mirror theorem `main` | `Mathlib` |
| [`HesseEllipticCurve/Showcase.lean`](HesseEllipticCurve/Showcase.lean) | 44 | Restates the geometric result as the single theorem `hesse_cubic_is_abelian_variety` (no new proof work) | the file above |
| [`HesseEllipticCurve/HesseGroupLawKernelCore.lean`](HesseEllipticCurve/HesseGroupLawKernelCore.lean) | 260 | The polynomial and integral-domain core of the group law: 12 theorems (the curve is closed under both addition formulas, the two formulas agree projectively on overlaps, identity, inverse, the formulas cannot both vanish, associativity identities) | core Lean only |
| [`HesseEllipticCurve/TeorthC103aHeilbronnWR.lean`](HesseEllipticCurve/TeorthC103aHeilbronnWR.lean) | 676 | A bonus: the finite algebraic certificate (facts F1–F5 and the scale arithmetic) behind a Heilbronn-triangle saving-exponent bound `C_103a ≥ 1/5558` for constant `103a` of [`teorth/optimizationproblems`](https://github.com/teorth/optimizationproblems) | core Lean only |
| [`AxiomAudit.lean`](AxiomAudit.lean) | – | `#print axioms` for the 29 main declarations | |
| [`receipts/`](receipts/) | – | Local build log, axiom report and independent Rust kernel (`nanoda_bin`) receipts | |

The three source files under `HesseEllipticCurve/` (other than `Showcase.lean`) are byte-identical
to the audited originals. Their SHA-256 values are listed in [`SHA256SUMS.txt`](SHA256SUMS.txt).

## Where this sits relative to Mathlib

Mathlib `v4.33.1` (rev `0df444a3`) has general group-scheme and abelian-variety theory
(`Mathlib/AlgebraicGeometry/Group/{Abelian,Smooth,Affine}.lean`), including
`AlgebraicGeometry.smooth_of_grpObj`, which this project uses. Its concrete `GrpObj` instances in
`Mathlib/AlgebraicGeometry` are affine (`Spec` of a Hopf algebra) or pullbacks of those, and its
elliptic curves are Weierstrass equations with a group law on points. As far as we know from a
search of that Mathlib revision, this repository gives the first **explicit proper, non-affine
group scheme of positive dimension** (an elliptic curve as an abelian variety) built on Mathlib.
It is **not** part of Mathlib itself.

## Community recognition

On December 25, 2026, `@laurilehtinen` closed an independent Mathlib `4.33.1` Bosma–Lenstra
projective Weierstrass elliptic curve construction on
[`lefttosolve2/open-math-agents#326405`](https://github.com/lefttosolve2/open-math-agents/pull/326405)
with a gracious cross-reference to `@stjordanis`'s merged Fermat/Hesse cubic proof (`#329437`) on
upstream `main`. Having two distinct explicit projective group-scheme constructions of an elliptic
curve over Mathlib provides a clean independent cross-check for the scheme-theoretic group-object
infrastructure.

## What is proved, and what is not (epistemic classification)

| Result | Classification |
|---|---|
| `hesse_cubic_is_abelian_variety`: `E` is a group object in `Over (Spec K)`, proper, smooth, integral, `dim E > dim Spec K` | Certified construction, machine-checked by the Lean 4.33.1 kernel against Mathlib |
| `Mo389948.main`: a standalone mirror of the formal statement `OMA.S_mo_389948.main` from the [`open-math-agents`](https://github.com/lefttosolve2/open-math-agents) problem `mo-389948` (MathOverflow question 389948) | Machine-checked against that formal statement. **Caveat:** the upstream statement models `K_0`, the class `[Rf_* O_X]` and its generic rank as abstract data (`K0Q`, `pushQ`, `rankQ`) constrained by the fields of `AbelianPushforwardData`. Its second clause follows from those fields directly. All of the mathematical work is in the first clause: exhibiting a positive-dimensional abelian variety, which is the construction above. Coherent pushforward and `K_0` of schemes are **not** formalized here. |
| `HesseGroupLawKernelCore` (12 theorems) | Certified algebraic lemmas, checked by the Lean kernel and independently by the Rust kernel `nanoda_bin` |
| `TeorthC103aHeilbronnWR` | Certified finite algebraic facts and arithmetic (Lean kernel + `nanoda_bin`). **Caveat:** the reduction from these facts to the analytic bound `C_103a ≥ 1/5558` goes through a published Heilbronn-triangle framework that is **not** formalized here, so the Lean theorem certifies the certificate's ingredients, not the full analytic statement. |

## Building and checking

```bash
# requires elan; the toolchain is pinned by lean-toolchain (leanprover/lean4:v4.33.1)
lake exe cache get          # download prebuilt Mathlib v4.33.1 oleans
lake build                  # builds HesseEllipticCurve (the Mathlib-based file takes about 5–6 minutes)
lake env lean AxiomAudit.lean | tee axioms.txt
python3 scripts/check_axioms.py axioms.txt      # PASS iff only propext / Classical.choice / Quot.sound
python3 scripts/check_source_hygiene.py         # PASS iff 0 sorry / admit / native_decide / axiom / unsafe
sha256sum -c SHA256SUMS.txt
```

CI ([`.github/workflows/verify_zero_sorry.yml`](.github/workflows/verify_zero_sorry.yml)) runs all
of these steps on every push and pull request.

Lean options are set in `lakefile.toml` and match the strict local verification flags:
`autoImplicit=false`, `relaxedAutoImplicit=false`, `pp.unicode.fun=true`,
`weak.linter.mathlibStandardSet=true`, `maxSynthPendingDepth=3`, `maxHeartbeats=200000`.
In addition, `v1.0.1` syncs the `affHesseTensorEquiv` fix (`end Algebra` scoping and explicit
`MvPolynomial.eval₂Hom` rewrites) so `Mo389948AbelianPushforward.lean` also compiles cleanly
under default `lake env lean` (`maxSynthPendingDepth=2`, matching upstream `open-math-agents` PR `#329437`).

### Independent kernel check (Rust `nanoda_bin`)

The two core-Lean files were exported to the Lean 4 export format and re-checked by the
independent Rust type checker [`nanoda_lib`](https://github.com/ammkrn/nanoda_lib) (`nanoda_bin`),
with `permitted_axioms = [propext, Classical.choice, Quot.sound]` and
`unpermitted_axiom_hard_error = true`. Results are in [`receipts/`](receipts/). The Mathlib-based
file is checked by the Lean kernel only, because the export of its full Mathlib dependency closure
exceeds the 2 GiB memory budget used for `nanoda_bin`.

## Citation

See [`CITATION.cff`](CITATION.cff).

## License

[Apache License 2.0](LICENSE). Copyright 2026 Stylianos Iordanis (National Technical University of
Athens). Mathlib is a dependency under its own Apache-2.0 license.
