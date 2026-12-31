---
nrhp_ref: '82001707'
name: Christ Church
state: vermont
county: Windham
city: Guilford
address: Melendy Rd. and US 5
gers_id: 968a3b8e-f00f-4bb1-9799-e9efe729da31
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix verified vs
  photo: nave cut to 15.2x10.5 m, 3 front/4 side Gothic sash, 60 ft two-stage crenellated pinnacled tower
  replacing pyramid cap, dentils. Still held: pinnacles are small cones vs photo''s tall spiky pinnacles,
  sacristy reads as offset side wing, front entrance/blind-arch detail barely legible, assumptive identity.'
lon: -72.57451128333334
lat: 42.81571653333333
eave_height_m: 5.2
total_height_m: 18.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001707.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001707.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001707
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Fix verified
    vs photo: nave cut to 15.2x10.5 m, 3 front/4 side Gothic sash, 60 ft two-stage crenellated pinnacled
    tower replacing pyramid cap, dentils. Still held: pinnacles are small cones vs photo''s tall spiky
    pinnacles, sacristy reads as offset side wing, front entrance/blind-arch detail barely legible, assumptive
    identity.'
  sculptor_agent: null
  judge_agent: independent (judge-windham-b)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.0
footprint_problem: named footprint 43m south of NRHP point; sacristy merged in outline
sculpt: sculpt.py
anchor:
  lon: -72.57451128333334
  lat: 42.81571653333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000006b92697ec62452c013ded4f665684540253493b9c32452c0a26aaadd65684540b4c068a0c32452c005943c8d6a684540fb6c2e48c42452c0d50fa0956a684540dd0e6844c42452c0b10573aa6b68454029a3db5cc62452c022799dc36b6845406b92697ec62452c013ded4f665684540
  bbox:
  - -72.5746151
  - 42.8156087
  - -72.5744401
  - 42.8157887
publishable: false
---

# 82001707 — Christ Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; stage-4 = judge gate on
stage-3 geometry), `stage-5.gltf` (largest-discrepancy fix).
Stage-5 = candidate. **Stage-3 HELD by independent judge (see JUDGE.md);
stage-5 awaiting independent re-judge; no new score claimed.**

## Evidence

- 1818 Christ Church Guilford: 1-story temple-form clapboard 38ft 3-bay north gable front x 50ft 4-bay deep, Guilford slate gable roof, dentil cornice, 20/20 sash semicircular blind arches, central 2-stage bell tower 12x16.5x60ft Gothic crenellation/pinnacles, rear sacristy wing.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 968a3b8e score 25.0, dist 42.9m, area 259m2, named 'Christ Church'; evidence ["name-sim 1.00 'Christ Church'"]. Rejected neighbours: d6853fdd (13, 171m), 38dbc3e7 (4, 36m). Anchor = footprint ring vertex-mean (-72.57451128333334, 42.81571653333333), never
the NRHP point ([-72.57455204299998, 42.81617375400003]). Identity: assumptive-nearest (weak score, form/size/address convergence; flagged).
Footprint problem: named footprint 43m south of NRHP point; sacristy merged in outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 88°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   3 front bays, 4 side bays, window bands [(1.2, 4.2)].
3. Materials/refinement: clapboard texture, wall [0.93, 0.92, 0.88], roof [0.32, 0.34, 0.38];
   eave 5.2 m, roof ridge 8.8 m, overall 18.3 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage-5 fix (largest discrepancy)

Judge (stage 3, mean 2.9, HELD): Rectangular 19.6x13.8 m block oversizes the documented 38x50 ft (11.6x15.2 m) temple form and absorbs the rear sacristy; front/side bays are swapped (4 front, 3 side vs documented 3x4), and the 60 ft tower is a single square stage with pyramid cap and two arch windows, lacking the two-stage Gothic crenellation, pinnacles and blind-arch sash treatment.

Fix applied: Nave cut to documented 50 ft depth x ~34 ft width (15.2x10.5 m) with the rear sacristy as a separate lower west wing instead of one 19.6x13.8 m block; bays corrected to 3 front / 4 side tall Gothic sash with dentil brackets; tower rebuilt as the documented 60 ft two-stage Gothic tower (crenellated parapets, corner pinnacles, blind-arch sash) replacing the single square stage with pyramid cap.
