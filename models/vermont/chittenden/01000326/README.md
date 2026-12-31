---
nrhp_ref: '01000326'
name: Richmond Congregational Church
state: vermont
county: Chittenden
city: Richmond
address: Jct. of Bridge and Church St.
gers_id: 10989a9a-9597-4d54-9cda-bfdf44bebda0
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: white
  clapboard/green tower palette, pedimented porch, arched stained-glass window, and church/apse/office
  blocks differentiated. Remaining: open 3rd-story colonnade is cream slits, front window clipped by porch,
  3-sided apse not readable, blocks look disjoint/warped in merged outline. No regression.'
lon: -72.99526130833333
lat: 44.403690675
eave_height_m: 6.2
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000326.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000326.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000326
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Fix lands: white
    clapboard/green tower palette, pedimented porch, arched stained-glass window, and church/apse/office
    blocks differentiated. Remaining: open 3rd-story colonnade is cream slits, front window clipped by
    porch, 3-sided apse not readable, blocks look disjoint/warped in merged outline. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 2.5
footprint_problem: named footprint; church+apse+office extension merged in outline, modelled as main mass
  with tower
sculpt: sculpt.py
anchor:
  lon: -72.99526130833333
  lat: 44.403690675
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005679a7a7b43f52c0ca439550b033464019cb4f05b73f52c0eaf81ee4ab334640939dc8ddb13f52c040c7a244a6334640e2b611aaaf3f52c038f8c264aa3346402f3ab423b03f52c014364de9aa3346405f341aafaf3f52c0d2883ec4ab334640d58ff238b13f52c07eb2bd71ad334640ed44ee8eb13f52c0dd02aed0ac334640ece52d0db23f52c036be405aad334640e0d517aeb33f52c025b5abebab3346404b7265f5b33f52c0374eaf39ac334640e0c1aad5b23f52c077c13b54ae3346405679a7a7b43f52c0ca439550b0334640
  bbox:
  - -72.9955457
  - 44.4035116
  - -72.9950967
  - 44.4038182
publishable: false
---

# 01000326 — Richmond Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- Richmond Congregational Church, Colonial Revival, clapboard/vinyl + green shingle tower, bell tower with open 3rd-story colonnade and finial, pedimented entry porch, 3-sided apse, stained glass, office extension south 4-bay 2-story, hipped wing.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 10989a9a score 51.7, dist 13.3m, area 582m2, named 'Richmond Congregational Church'; evidence ['dist 13.3m', "name-sim 1.00 'Richmond Congregational Church'"]. Rejected neighbours: 9c6f34a8 (39, 1m), 3670e30c (34, 6m). Anchor = footprint ring vertex-mean (-72.99526130833333, 44.403690675), never
the NRHP point ([-72.99557588199997, 44.40385177500008]). Identity: confident.
Footprint problem: named footprint; church+apse+office extension merged in outline, modelled as main mass with tower.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 143°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: clapboard texture, wall [0.95, 0.94, 0.9], roof [0.3, 0.32, 0.36];
   eave 6.2 m, roof ridge 10.0 m, overall 15.2 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.10/5** (massing_roof 2, openings_bays 2, features 2, materials_color 2.5, footprint_fit 2).
Largest discrepancy: Church+apse+office extension merged into one 38x36m long mass; bell tower is a squat stub with pyramid cap, no open 3rd-story colonnade/finial, large arched front stained-glass window absent, pedimented porch is a flat slab, windows sparse green slits on beige instead of white clapboard/green shingle tower.

Stage-5 changes, addressing that discrepancy first: Merged outline subdivided into church, 3-sided apse, south office extension and hipped wing (no single long mass); bell tower raised with an open colonnade stage (corner columns + paired arches), green-shingle (accent) tower/cap and finial; large arched front stained-glass window added into the gable; pedimented entry porch rebuilt with columns and a gable pediment roof instead of a flat slab; white clapboard palette, wider arched windows.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: confident (named footprint, merged outline); footprint problem: named footprint; church+apse+office extension merged in outline, modelled as main mass with tower.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 222dee2ee88361016f4bb17912bd6078) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
