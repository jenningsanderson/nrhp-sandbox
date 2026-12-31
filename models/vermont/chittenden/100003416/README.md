---
nrhp_ref: '100003416'
name: Stannard House
state: vermont
county: Chittenden
city: Burlington
address: 3 George St.
gers_id: 6a40954c-1ef8-4498-a6bd-6bf20b4d9c92
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Photos not digitized,
  judged on Sec.7. Fix lands: brick main block/wing differentiated from clapboard north addition, porches
  added. Remaining: addition is a blank oversize box, 4-bay wing rhythm sparse, Greek Revival detail absent,
  windows irregular X in merged outline. No regression.'
lon: -73.21526871
lat: 44.48061179
eave_height_m: 6.8
total_height_m: 10.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003416.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003416.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003416
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Photos not digitized,
    judged on Sec.7. Fix lands: brick main block/wing differentiated from clapboard north addition, porches
    added. Remaining: addition is a blank oversize box, 4-bay wing rhythm sparse, Greek Revival detail
    absent, windows irregular X in merged outline. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 2.5
  - 3.5
  - 2.5
footprint_problem: none; point-in footprint, wing/addition merged in outline
sculpt: sculpt.py
anchor:
  lon: -73.21526871
  lat: 44.48061179
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000400d8409c84d52c09b7faac07f3d464077e4fed9c54d52c0e27327d87f3d4640a17ab5edc54d52c08117c792833d4640e2804c21c64d52c0c3d84290833d46402f7ab82ec64d52c080530e1c863d4640d61a4aedc54d52c03e92921e863d46403b5684f6c54d52c043ed6de9873d4640e1d39cbcc84d52c055fc3acb873d464046f8cdb3c84d52c003d60517863d4640b79ca62ac84d52c01513e51c863d4640400d8409c84d52c09b7faac07f3d4640
  bbox:
  - -73.215377
  - 44.4804612
  - -73.2152009
  - 44.4807102
publishable: false
---

# 100003416 — Stannard House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- c.1850 Stannard House, brick Greek Revival main block oriented N-S fronting George St, slate gable roof, 2-story 4-bay brick wing north, c.1925 2-story north addition clapboard, porches. Photos PDF not digitized.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 6a40954c score 90.0, dist 0.0m, area 298m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 4b78eb02 (32, 8m), 9e9079f6 (30, 10m). Anchor = footprint ring vertex-mean (-73.21526871, 44.48061179), never
the NRHP point ([-73.21532999999994, 44.48068000000006]). Identity: confident.
Footprint problem: none; point-in footprint, wing/addition merged in outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 92°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: brick texture, wall [0.58, 0.29, 0.21], roof [0.3, 0.32, 0.36];
   eave 6.8 m, roof ridge 10.2 m, overall 10.9 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.10/5** (massing_roof 2, openings_bays 2, features 2, materials_color 2, footprint_fit 2.5).
Largest discrepancy: Photos not digitized, judged on Sec.7: brick main block, 4-bay wing and clapboard addition merged into one 29m-long single gable mass with no material differentiation, porches absent, windows white slits clustered at the ends, brick renders beige.

Stage-5 changes, addressing that discrepancy first: Merged outline subdivided with material differentiation: brick Greek Revival main block, 2-story 4-bay brick wing and clapboard (trim) north addition under separate gable roofs (no 29 m single mass); porches added at the main front and wing; sash widened/regularised across all three blocks; saturated brick palette, white slit windows replaced by dark glass.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: confident (point-in footprint, merged outline); footprint problem: none; point-in footprint, wing/addition merged in outline.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 3eb10d4cbe9d51f2c7cdbc093925e6e7) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
