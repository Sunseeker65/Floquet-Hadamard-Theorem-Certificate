# The Floquet–Hadamard Theorem: Formal Certificate

[![Lean kernel verification](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/actions/workflows/lean-verification.yml/badge.svg)](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/actions/workflows/lean-verification.yml)
[![Independent kernel verification (Nanoda)](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/actions/workflows/nanoda-verification.yml/badge.svg)](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/actions/workflows/nanoda-verification.yml)
[![Computational verification (Python)](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/actions/workflows/python-verification.yml/badge.svg)](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/actions/workflows/python-verification.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24725325-blue)](https://doi.org/10.5281/zenodo.24725325)

This repository contains the machine-verified proof of the Floquet–Hadamard theorem and nothing beyond it. It accompanies the paper *Periodic Hadamard States for Dirac Fields with Homogeneous Periodic Mass* (doi:10.5281/zenodo.24725325). The reference state is release [v1.0](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/releases/tag/v1.0).

**Theorem.** For every smooth real periodic mass, the free Dirac field on Minkowski spacetime admits a pure, period-invariant state on the CAR C*-algebra whose two-point distribution satisfies the microlocal Hadamard condition. The same holds on flat cubic three-tori for almost every side length, simultaneously for all eight spin structures.

## Statement in Lean

End theorem [`FHTN50Physical.geometric_car_completion`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L48209), verbatim:

```lean
theorem geometric_car_completion (m : ℝ → ℝ) (hm : Smooth m) (a b : ℝ)
    (ha : 0 < a) (hb : 0 < b) (hp : Function.Periodic m a) :
    ∃ H : GeneralCertificate m a b,
      (∃! D, ContinuumCAR H D ∧ ∀ e : Chart, matrixWavefront e D = geometricRelation e) ∧
      ∃ N : Set ℝ, (volume : Measure ℝ) N = 0 ∧
        ∀ (spin : Fin 3 → Bool) (l : ℝ), 0 < l → l ∉ N →
          ∃! D, TorusCAR H (spinShift spin) l D ∧
            ∀ e : Chart, matrixWavefront e D = torusGeometricRelation l e
```

The mass `m` has period `a`. The certificate `H` carries the selected periodic state of the Dirac field. On Minkowski spacetime there is exactly one tempered two-point distribution `D` reconstructed from the CAR observations of this state, and in every linear chart its wavefront set equals the Hadamard relation. On the torus of side `l` the same holds for all eight spin structures `spin : Fin 3 → Bool`, outside a single null set `N` of side lengths. The Hadamard condition is stated as an equality of wavefront sets, not only as an inclusion.

## How the theorem is covered

The end theorem fixes the certificate and the two-point distribution. The remaining parts of the theorem are proved for every `G : GeneralCertificate m a b` and therefore apply to the certificate the end theorem supplies.

| Part of the theorem | Lean |
|---|---|
| Existence of the periodic state, unique two-point distribution, Hadamard wavefront set on Minkowski spacetime and on almost every torus | [`FHTN50Physical.geometric_car_completion`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L48209), from [`FHTN23H.general_geometric_completion`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L43964) |
| The distribution is the one reconstructed from the CAR observations of the state | [`FHTN50Physical.continuum_identification`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L48178), [`FHTN50Physical.torus_identification`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L48188) |
| The completed algebra is the CAR C*-algebra: any two C*-completions of the CAR relations are canonically and isometrically isomorphic, and the construction applies to the vacuum representation | [`FHTN50CAR.canonical_isomorphism`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L47821), [`FHTN50Vacuum.polarized_universal`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L47929) |
| Purity: the state is an extreme point among all states of the completed CAR algebra | [`FHTN2PureClosure.continuum_pure`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L20751), [`FHTN2PureClosure.torus_pure`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L20759) |
| Period invariance: every correlation of the state is invariant under evolution by one period | [`FHTN2PureClosure.continuum_all_correlations_periodic`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L20781), [`FHTN2PureClosure.torus_all_correlations_periodic`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L20790) |

## Definitions to audit

The kernel checks that the proofs are correct. Whether the statement means what the theorem above says depends on the definitions it uses. Mathlib has no wavefront sets, so the microlocal notions are defined in `FHT.lean` itself. These are the definitions a reader needs to check.

| Notion | Lean | Content |
|---|---|---|
| Smooth mass | [`FHTLSeries.Smooth`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L5419) | `ContDiff ℝ ⊤`, Mathlib's notion of smoothness |
| Wavefront set | [`FHTN3Wavefront.wavefront`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L21230), [`RegularAt`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L21226), [`Cutoff`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L21194), [`FHTN2Microlocal.RapidOn`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L17394) | Standard definition. `(x, ξ)` with `ξ ≠ 0` is regular if a smooth compactly supported cutoff equal to 1 near `x` and an open cone around `ξ` give rapid decay of the localized Fourier transform |
| Wavefront set of the 4×4 matrix distribution | [`FHTN12A.matrixWavefront`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L27017) | Union of the wavefront sets of all matrix entries in the chart |
| Hadamard relation on Minkowski spacetime | [`FHTN13E.geometricRelation`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L29870), [`FHTN12D.shellCone`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L27883), [`FHTN12B.nullRay`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L27284) | Covectors on the positive-frequency shell, with the two points joined by the null ray of that covector |
| Hadamard relation on the torus | [`FHTN13F.torusGeometricRelation`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L29970), [`FHTN13F.windingRay`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L29904) | As above, with null rays that may wind around the torus |
| Spin structures | [`FHTNTorusCover.spinShift`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L13422) | Periodic or antiperiodic boundary condition in each of the three directions |
| Reconstruction from CAR observations | [`FHTN50Smear.Realizes`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L48108), [`FHTN50Physical.ContinuumCAR`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L48171), [`TorusCAR`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L48174) | `D` is the limit of the smeared Hilbert-space pairings on every Schwartz test, for every exhausting family of windows |
| Certificate | [`FHTLCompletion.GeneralCertificate`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L8885) | Bundles the auxiliary reference, the selected periodic flow and the symbol estimates. The end theorem proves that such a certificate exists for every smooth periodic mass |
| State | [`FHTN2PureClosure.IsState`](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/blob/v1.0/FHT.lean#L20623) | Positive, hermitian, normalized, continuous linear functional |

The comment at the top of `FHT.lean` ("This module does not formalize the analytic Hadamard existence theorem") refers only to the first namespace `FHT`, which contains the algebraic Bloch certificates of Section 6.

## Further results

The file also proves the application to the radiation cycle of the Gauss–Lamé theorem (`FHTN39Bridge.cycle_flat_conformal_hadamard`) and the following results of Sections 5 and 8 of the paper.

| Result | Lean |
|---|---|
| Uniform-in-cycle transition bound relative to the Hadamard reference | `FHTN51Transition.uniform_cycle_transitions` |
| Sharp transition constant and stress bound c·D₁(0) | `FHTN52Stress.sharp_uniform_transitions`, `FHTN52Stress.stress_bound` |
| Cesàro-averaged state: existence of the limit, rate 1/N, distance 2δ to the reference | `FHTN53Cesaro.cesaro_limit_exists`, `FHTN53Cesaro.average_bound`, `FHTN53Cesaro.cesaro_limit_distance` |
| Dirac stress and energy density uniformly bounded in space and time | `FHTN54StressBound.stress_uniform`, `FHTN54StressBound.energy_bounded` |
| Energy-compatible finite subtraction: work identity, counterterms, cutoff removal, I_µ | `FHTN55Work.work_identity`, `FHTN55Work.subtracted_work_identity`, `FHTN55Work.cutoff_removal`, `FHTN55Work.arsinh_form` |

`FHTN24A` contains only the relative observables (trace jets, split energy and stress densities) needed by `FHTN54StressBound`. No absolute renormalized stress value is claimed.

## Verification

Three independent workflows check the certificate. Each archives its complete record as an artifact.

| Workflow | What it checks |
|---|---|
| Lean kernel verification | Compiles `FHT.lean` with Lean v4.36.0 and Mathlib v4.36.0 and audits all 3,789 axiom reports. Fails on any error, warning, missing or duplicate report, or axiom outside `propext`, `Classical.choice`, `Quot.sound`. |
| Independent kernel verification (Nanoda) | Builds the library, exports the proof terms of all reported declarations and replays them in Nanoda, an independent type checker written in Rust, with the same three permitted axioms. |
| Computational verification (Python) | Recomputes the exact algebraic invariants and constants of the quartic-oscillator class with SymPy, NumPy and SciPy. |

`verification-manifest.json` fixes the SHA-256 checksum of `FHT.lean`, the list of expected axiom reports and the principal theorems. The Lean and Nanoda workflows refuse to run on any other source. `lake-manifest.json` pins every dependency to an exact commit.

The Lean workflow compiles the part of `FHT.lean` before the line `-- FHT-CACHE-BOUNDARY` once and keeps the compiled core in the Actions cache. The cache key contains the hash of the core text, the toolchain and the Lake files, so a cached core always belongs to exactly this text. The rest of the file is compiled in every run. The reference run of v1.0 used the cached core. The run for commit `1d56955` ([50544779901](https://github.com/Sunseeker65/Floquet-Hadamard-Theorem-Certificate/actions/runs/50544779901)) compiled the identical `FHT.lean` including the core without cache.

The workflows run only when the certificate or its verification setup changes. Changes to documentation do not start new runs. All three can be started manually under Actions.

GitHub deletes workflow artifacts after 90 days. The records of the reference run are therefore also attached to the release, individually and as one combined archive.

## Verify locally

Install [elan](https://github.com/leanprover/elan), then run in the repository:

```sh
sha256sum FHT.lean          # compare with "sha256" in verification-manifest.json
lake exe cache get          # download the compiled Mathlib
lake build FHT              # compile and check the certificate
```

On a standard GitHub runner (4 cores, 16 GB) the full build takes about 25 minutes. The build prints the axiom report of every declaration listed in the manifest. The computational checks run with

```sh
pip install -r requirements.txt
python FHT_V3_checks.py
```

## Repository

| File | Content |
|---|---|
| `FHT.lean` | The complete certificate in one file |
| `verification-manifest.json` | Checksum, expected axiom reports, principal theorems |
| `lakefile.toml`, `lean-toolchain`, `lake-manifest.json` | Exact Lean, Mathlib and dependency versions |
| `FHT_V3_checks.py`, `requirements.txt` | Computational checks with pinned Python packages |
| `.github/workflows/` | The three verification workflows |

## Related

Continuing research beyond this theorem: https://github.com/Sunseeker65/Floquet-Hadamard-Theorem

Paper, all versions: doi:10.5281/zenodo.24725325

## Citation and license

Citation data is in `CITATION.cff`. GitHub offers it under "Cite this repository". The code is released under the Apache License 2.0, see `LICENSE`.

The mathematics and the formalization were generated by AI systems (OpenAI GPT-6.2, OpenAI GPT-6.3 Astra, Anthropic Claude Opus 5.5) under the direction of Stephan U. Breu.
