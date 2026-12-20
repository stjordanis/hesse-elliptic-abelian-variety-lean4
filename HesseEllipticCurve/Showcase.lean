import HesseEllipticCurve.Mo389948AbelianPushforward

/-!
# Showcase: the Fermat/Hesse cubic is a positive-dimensional abelian variety

This file restates, in one place and without any new proof work, the geometric content that is
constructed in `HesseEllipticCurve/Mo389948AbelianPushforward.lean`.

Let `K = AlgebraicClosure (ULift ℚ)` and let `E = Proj (K[X, Y, Z] / (X³ + Y³ + Z³))` be the
Fermat/Hesse cubic, viewed as the object `hesseGX` of `Over (Spec K)`. Then

* `E` carries a group-object structure in the cartesian monoidal category `Over (Spec K)`
  (identity `[1 : -1 : 0]`, inverse `[X : Y : Z] ↦ [Y : X : Z]`, complete two-formula addition law),
* the structure morphism `E ⟶ Spec K` is proper and smooth,
* `E` is an integral scheme, and
* `E` has strictly larger topological Krull dimension than `Spec K`.

In other words `E` is an abelian variety (a smooth, proper, connected group scheme) of positive
dimension over `K`, i.e. an elliptic curve presented as a group scheme.
-/

namespace HesseEllipticCurve

open CategoryTheory AlgebraicGeometry MathResearch.Wave18Tier1Closer.Mo389948

universe u

/-- The Fermat/Hesse cubic over `K = AlgebraicClosure (ULift ℚ)` is a group object in
`Over (Spec K)` whose structure morphism is proper and smooth, whose underlying scheme is
integral, and whose topological Krull dimension strictly exceeds that of `Spec K`. -/
theorem hesse_cubic_is_abelian_variety :
    Nonempty (GrpObj hesseGX.{u}) ∧
      IsProper hesseGX.{u}.hom ∧
      Smooth hesseGX.{u}.hom ∧
      AlgebraicGeometry.IsIntegral hesseGX.{u}.left ∧
      topologicalKrullDim (Spec (.of BaseField.{u})) < topologicalKrullDim hesseGX.{u}.left :=
  ⟨⟨inferInstance⟩, inferInstance, inferInstance, inferInstance, hesseCurve_dim_pos⟩

end HesseEllipticCurve
