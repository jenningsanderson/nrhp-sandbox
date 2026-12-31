---
nrhp_ref: '91001613'
name: Oak Hill Cemetery Chapel
state: vermont
county: Windham
city: Bellows Falls
address: Off Pleasant St.
gers_id: 3b94698e-c6ad-4ff7-9c92-2e66add7535e
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Fix verified: 3-bay
  front porch on posts with balustrade/steps, stick screen at gable peak, brick foundation/chimney, documented
  size. Still held: porch roof reads shed not hip, board-and-batten battens invisible (plain cream walls),
  side fenestration sparse.'
lon: -72.4519819875
lat: 43.1255180625
eave_height_m: 4.2
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001613.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001613.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001613
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Fix verified:
    3-bay front porch on posts with balustrade/steps, stick screen at gable peak, brick foundation/chimney,
    documented size. Still held: porch roof reads shed not hip, board-and-batten battens invisible (plain
    cream walls), side fenestration sparse.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-b)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.5
footprint_problem: assumptive nearest 28m, size matches 20.5x26.5ft + porch
sculpt: sculpt.py
anchor:
  lon: -72.4519819875
  lat: 43.1255180625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000005ce49eaeee1c52c02700b50710904540b6bf0ef7ec1c52c05d8940f50f904540b6bf0ef7ec1c52c0cefc6a0e10904540e0cb8e9eec1c52c0e63e390a1090454010502b96ec1c52c01519c2d611904540b08c0dddec1c52c0d35746d911904540870d60dbec1c52c01547d4fa119045402d49f9a4ee1c52c0747d1f0e129045405ce49eaeee1c52c02700b50710904540
  bbox:
  - -72.452068
  - 43.125487
  - -72.4519401
  - 43.125551
publishable: false
---

# 91001613 — Oak Hill Cemetery Chapel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- Oak Hill Cemetery Chapel: 1.5-story 3x3-bay Gothic/Queen Anne vernacular 20.5x26.5ft, board-and-batten, gable roof stick screen gable peak, 3-bay hip-roof front porch turned posts stick balustrade, brick foundation.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 3b94698e score 12.0, dist 28.0m, area 69m2; evidence []. Rejected neighbours: 8b78da14 (5, 35m), 8a915e91 (2, 38m). Anchor = footprint ring vertex-mean (-72.4519819875, 43.1255180625), never
the NRHP point ([-72.45239842899997, 43.12561533100006]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: assumptive nearest 28m, size matches 20.5x26.5ft + porch.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 178°,
   front facade S side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 3 side bays, window bands [(1.0, 3.2)].
3. Materials/refinement: clapboard texture, wall [0.9, 0.86, 0.76], roof [0.25, 0.25, 0.27];
   eave 4.2 m, roof ridge 7.2 m, overall 7.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 3.1, HELD): Massing is close (10.3x6.9 m vs 20.5x26.5 ft plus porch) but the three-bay hip-roof front porch with turned posts and stick balustrade is a flat slab with rail, board-and-batten is rendered as tan clapboard, and the stick screen at the front gable peak is absent.

Fix applied: Porch rebuilt as the documented 3-bay hip-roof front porch on turned posts with stick balustrade, lattice skirt and central steps spanning the east gable facade (flat slab with rail removed); board-and-batten walls (vertical battens over plain texture instead of tan clapboard), stick screen with pointed drop at the front gable peak, brick foundation band and square brick ridge chimney.
