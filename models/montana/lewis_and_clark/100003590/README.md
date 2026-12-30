---
nrhp_ref: '100003590'
name: Lyman-Neel Residence
state: montana
county: Lewis and Clark
city: Helena
address: 309 N. Rodney St.
gers_id: cb88f821-2d7f-403a-9548-6daec941b387
status: finished
publishable: true
held_reason: null
lon: -112.03310048125
lat: 46.58725265
eave_height_m: 4.94
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003590.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003590.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003590
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.03310048125
  lat: 46.58725265
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000010000000a97fb50f1e025cc049d0a9752c4b4740328e36331f025cc0b324404d2d4b4740c6ee4cb21f025cc06cee43392c4b474007f5e3e51f025cc0fbd63d682c4b47401389f83d20025cc0e48002942b4b47406126400320025cc0fc94be6b2b4b474072045f8720025cc02c7bb71e2a4b474073524e6a1e025cc0f7c95180284b4740740d33341e025cc0eb49aa00294b47407aea47791c025cc0273a819f274b47404b523ea91b025cc0e5fc039b294b474027bb3e181d025cc055e0bfd42a4b4740090154cc1c025cc0317a6ea12b4b4740867e5cd11c025cc06d640dcd2b4b4740d3d050ed1d025cc090c4268d2c4b4740a97fb50f1e025cc049d0a9752c4b4740
  bbox:
  - -112.0332354
  - 46.5871467
  - -112.0329383
  - 46.58732
  index_anchor_offset_m: 2.32
---

# Lyman-Neel Residence — NRHP 100003590 (Lewis and Clark tranche D rebuild)

Bespoke sculpt from scratch in `sculpt.py` (stages: 1 massing,
2 openings/features, 3 refinement). `candidate.gltf` is stage 3;
`iteration-1/2/3.png` are renders via `pipeline/render_gltf_png.py`.
Not published: `models-by-gers/` and the county `index.yaml` are untouched.

- GERS: `cb88f821-2d7f-403a-9548-6daec941b387`
- Anchor (sculpt origin): lon -112.03310048125, lat 46.58725265 — verified
  footprint-ring vertex mean from `county index.yaml anchor`
  (footprint source: conflation/montana-review-queue.json); footprint WKB decoded from
  the same registry in `sculpt.py`. Never the NRHP point.
- Heights: eave 6.1 m, total 9.5 m. Eave 6.1m/ridge 9.5m by photo proportion (two stories + attic); Overture ML 4.94m set aside as one-story.
- Materials: Cream stucco (ashlar texture at low contrast), dark asphalt roof, grey porch columns, dark glass.
- Nomination: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003590.pdf
  · Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003590.pdf
  · Asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003590

## Evidence (county index materials.evidence / old manual docstring, evidence only)

> "generally a two-story rectangular building with an early one-story rear addition"
> "steeply pitched intersecting gable roof of the main (west) portion"
> "A pyramidal roof on the west caps the attic story"
> "open porch spans the facade...features six Ionic columns"
> "glass-enclosed bay-vestibule with first-floor main entry centered on the facade"
> "two-story south facade has an exterior brick chimney"
> "saltbox style roof with the ridge running east-west"
> "original clapboard siding was covered in stucco"

## Improvements by stage

Stage 1 main + saltbox addition + intersecting/pyramidal roofs. Stage 2 six-column porch, glass vestibule, south bay, chimney, fenestration. Stage 3 foundation/cornice bands, shed dormers, second chimney.

## Gaps / labelled inference

- Intersecting-gable valleys simplified; pyramidal cap approximated as hip.
- Footprint jogs (garage-side) approximated; model rooted on west edge.
- Leaded-glass pattern not modeled (transom panel only).

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Rear addition reduced to the documented one-story saltbox (walls 3.0 m, slope to 4.05 m, rear windows/eave course) instead of the near-two-story blank block; centred glass bay-vestibule rebuilt as glazed front/cheeks with mullions, leaded transom band and cap, two-story bay window centred behind the Ionic porch, Ionic columns/capitals strengthened. Wall baseColorFactor added. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.

## Round 6 improvement (sculptor, not judge — 2026-12-29)

Held fix (re-judge: glass bay-vestibule/Ionic porch faces away, roof intersection messy): all large planes panelized (<=1.6 m), fenestration strengthened on the elevations the render shows — south two-story bay (larger windows, pilasters, string course), south main-wall windows, rear one-story saltbox side/rear windows + door + slope seams — plus stucco banding, corner pilasters, main/front-gable ridge caps, two dormers on the south-facing slope, bolder Ionic columns/capitals/bases, porch entablature, front-facade rhythm, chimney brick courses, dark stone foundation. `candidate.gltf` is now stage 6 (4,268 tris; bounds x -16.6..5.4, h 0.0..9.7, z -3.1..15.0); `iteration-6.png` rendered.

## Round 7 improvement (sculptor, not judge — 2026-12-29)

Judge round-6 largest discrepancy (blank main wall, navy thin chimneys,
hidden glass bay-vestibule/Ionic porch, messy checkered roof) addressed
by a stage-7 REBUILD aligned to footprint decomposition: footprint in
frame uv decomposes as main block u -7.5..4.9 x v 1.2..14.0
(12.4x12.8 m), west jog u -3.3..0 x v 0..1.2 (the glass bay-vestibule),
rear addition u -5.0..3.1 x v 14.0..21.9; earlier stages sat ~6 m south
of this decomposition. Stage 7 builds exactly that: two-story main
block, one-story saltbox rear addition, single clean intersecting-gable
+ pyramidal-cap roof system with one ridge cap (no checkered caps),
open porch spanning the west facade on six Ionic columns with capitals/
bases and entablature, centred glazed bay-vestibule in the footprint
jog with mullions and leaded transom, two-story south bay with leaded
transom, exterior south chimney rebuilt as a 1.25 m BRICK mass (stage-7
accent = brick; glass uses roof material, so no navy chimney), east
main wall above the saltbox and north wall fenestrated (regular rhythm,
labelled inference), rear saltbox windows/door/seams, stucco banding,
corner pilasters, brick foundation. Review queue has a single candidate
(score 100, runner-up 53.9): no rematch target; decomposition is the fix.
`candidate.gltf` is now stage 7 (3,464 tris; bounds x -12.8..13.0,
h 0.0..9.6, z -9.2..12.1); `iteration-7.png` rendered. No JUDGE.md or
index.yaml edit; not self-judged.

## Round 8 (fix loop, stage 8 — sculptor, not judge)

Judge round-7 largest discrepancy (glass bay-vestibule/Ionic detail indistinct, intersecting/pyramidal roof overscaled dark mass with messy ridges, porch roof black slab, openings irregular/X-glazed) addressed: porch roof re-clad pale with dentilled entablature; Ionic columns thickened with volute blocks; glass bay-vestibule given a bold cream glazing grid proud of the glass, leaded-diamond transom band and centred door leaf, with the same grid on the upper centred bay (two-story bay read); roof lightened to weathered shingle with shingle courses on both main slopes, clean ridge cap and pyramid hip-ridge trim; openings re-glazed as solid dark sash with cream cross mullions on west/south/east/north and the south bay. `iteration-8.png` two-panel standard+opposite/principal. `candidate.gltf` = stage 8 (5,344 tris, 776,526 bytes). No self-judge; JUDGE.md, index.yaml and models-by-gers untouched.

## Judge reviews

# 100003590 Lyman-Neel Residence — independent blind critical judge (stage 4)

- Sculptor: d17596af-251b-4edc-a79d-4338d74b9f23
- Judge: 188c6d7c-979f-44d1-ae55-f89a9674aee7 (different agent; blind — sculptor README/self-assessment not read)
- Evidence: nomination text/photo where digitized (labelled text-only/not-digitized where not), county index evidence, candidate.gltf bounds (21.9x18.0m bbox, h9.5m; 788 tris), sculptor iteration-3.png, judge-rendered iteration-4-judge.png (4 views).
- Rubric (each /5): Footprint fit, Massing/form, Roof, Facade/openings, Identity/materials/detail.
- Pass bar: footprint >= 3, no category < 3, mean >= 3.5.

| Footprint | Massing | Roof | Facade | Identity | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.0 | 3.5 | 3.0 | 3.0 | 3.0 | 3.10 | **FAIL** |

Two-story main block, intersecting/pyramidal attic roof intent, six-column porch, south chimney and stucco mass are present. The rear one-story addition renders as a large blank near-two-story block, the glass bay-vestibule is a dark blob rather than a centred glazed entry with bay windows on both stories, and leaded-glass transom/bay rhythm are not legible. Footprint jogs are approximated.

**Largest fix:** Reduce the rear addition to the documented one-story saltbox form and rebuild the centred glass bay-vestibule with two-story bay windows behind the Ionic porch.

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 3.0 / 3.0 / 3.5 / 3.0 (mean 3.20)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Rear addition correctly reduced to 1-story saltbox, but glass bay-vestibule/Ionic porch fix faces away/unverified; main roof intersection messy.
- Verdict: **HELD**

## REJUDGE — round 6 (independent judge round6, 2026-12-29)

- Re-judge agent: independent judge round6 (session unknown; did not sculpt this building)
- Viewed: `iteration-6.png` + README evidence/round-6 fix + prior JUDGE verdicts + candidate.gltf bounds/materials. No sculpt/index edits.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 3.0 / 3.0 / 3.0 / 3.0 (mean 3.10)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Largest discrepancy: Main two-story south wall in iteration-6 is largely blank cream paneling: documented south bay/windows and exterior brick chimney do not read (chimneys render as thin navy posts/striped stack, not brick masses), glass bay-vestibule/six Ionic columns remain hidden/fragmentary at left, and intersecting/pyramidal roof caps read as messy checkered ridges. One-story rear saltbox is correct.
- Verdict: **HELD**

## Round 7 independent re-judge (2026-12-29)

- Judge: independent subagent `8468f556-ea87-4829-90b1-c6f34afc6f78` (did not sculpt/fix this building); scored from `iteration-7.png`, opposite-azimuth judge render of `candidate.gltf` where single-panel, README evidence/gaps/round-7 fix, and prior JUDGE verdict. No sculpt.py/candidate/index.yaml edit by judge.
- Scores: massingRoof 3.5, openingsBays 3.0, features 3.5, materials 3.5, footprintFit 3.5, mean 3.40
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: Rebuild helps: six-column porch, saltbox rear, brick south chimney now read. But glass bay-vestibule/Ionic detail still not distinct, intersecting/pyramidal roof is an overscaled dark mass with messy ridges, porch roof is a black slab, openings irregular/X-glazed.
- Impossible / missing evidence: No rematch target; footprint decomposition followed. Leaded pattern/valleys simplified. Failure is mean, just below bar.

## Round 8 independent re-judge (2026-12-29)

- Judge: independent subagent `73e9697a-95cd-4ee3-b4fa-89853c7bb023` (did not sculpt/fix this building); scored from `iteration-8.png` (two-panel standard + opposite/principal), README evidence/gaps/round-8 fix, and prior JUDGE verdicts. Append only; no sculpt.py/candidate/index.yaml/models-by-gers edit by judge.
- Candidate sha256: `9696584f55a774099b25cda846e9c587e9980b92ca54f66ee55f803a0e2aa128`
- Scores: massingRoof 3.5, openingsBays 3.5, features 3.5, materials 3.5, footprintFit 3.5, mean 3.50
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **PASS**
- Largest discrepancy: Six-column Ionic porch, centred glass bay-vestibule with glazing grid, exterior brick south chimney, saltbox rear addition and intersecting/pyramidal main roof all read in the two panels; porch roof no longer a black slab and openings are regular sash. Remaining defects are render-level: intersecting-roof valleys/ridges still messy with pale triangulation patches and leaded detail simplified — not enough to drop a category below bar.
- Impossible / missing evidence: No rematch target; footprint decomposition followed. Leaded pattern/valleys simplified.
