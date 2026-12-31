---
nrhp_ref: '100002311'
name: District No.5 Schoolhouse
state: vermont
county: Chittenden
city: Underhill
address: 32 Pleasant Valley Rd.
gers_id: 5400c200-baaf-4963-ae4b-bbecdfc8c4c5
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Photos not digitized,
  judged on Sec.7. Fix lands: 3-bay gable front with centered entry, 6-bay sides (transposition corrected),
  cornice returns, white clapboard/metal roof. Remaining: chimney is a small cream stack not corbelled
  brick, paneled entry plain, several windows clipped to triangles. No regression.'
lon: -72.8954294
lat: 44.50882995
eave_height_m: 6.2
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002311.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002311.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002311
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Photos not digitized,
    judged on Sec.7. Fix lands: 3-bay gable front with centered entry, 6-bay sides (transposition corrected),
    cornice returns, white clapboard/metal roof. Remaining: chimney is a small cream stack not corbelled
    brick, paneled entry plain, several windows clipped to triangles. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3.5
footprint_problem: none; named point-in footprint
sculpt: sculpt.py
anchor:
  lon: -72.8954294
  lat: 44.50882995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001e04d31f503952c0485167ee21414640f0856e9b4e3952c0b42737401f414640206c674e4d3952c0662893bf204146404feacbd24e3952c0fa51c36d234146401e04d31f503952c0485167ee21414640
  bbox:
  - -72.8955154
  - 44.5087662
  - -72.8953434
  - 44.5088937
publishable: false
---

# 100002311 — District No.5 Schoolhouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- 1861 District No.5 Schoolhouse, 2-story 3x6-bay gable-front Greek Revival frame, clapboard, standing-seam metal roof, corbelled brick chimney, cornice returns, centered paneled entry. Photos PDF not digitized.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen 5400c200 score 112.2, dist 0.0m, area 95m2, named 'District No. 5 School'; evidence ['point-in-footprint', 'dist 0.0m', "name-sim 0.89 'District No. 5 School'"]. Rejected neighbours: a5c06f0b (6, 34m), 6f57d534 (0, 290m). Anchor = footprint ring vertex-mean (-72.8954294, 44.50882995), never
the NRHP point ([-72.89542999999998, 44.508830000000046]). Identity: confident.
Footprint problem: none; named point-in footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 129°,
   front facade E side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: clapboard texture, wall [0.95, 0.94, 0.9], roof [0.55, 0.57, 0.58];
   eave 6.2 m, roof ridge 9.4 m, overall 9.9 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.60/5** (massing_roof 3, openings_bays 2, features 2, materials_color 2.5, footprint_fit 3.5).
Largest discrepancy: Photos not digitized, judged on Sec.7: gable-front schoolhouse mass reads but six windows crowd the 3-bay front while 6-bay sides are near-blank (bays transposed), centered paneled entry and cornice returns not readable, corbelled chimney is an oversize black stack, white clapboard renders beige.

Stage-5 changes, addressing that discrepancy first: Transposed bays corrected: 3-bay gable front (centred paneled entry with pilasters/entablature flanked by sash) and 6-bay sides; cornice returns modelled at the front corners; corbelled chimney rebuilt narrower with corbel cap and seated on the ridge (not an oversize black stack); sash widened/regularised; white clapboard palette.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: confident (named point-in footprint); footprint problem: none; named point-in footprint.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 c2f2adacfd3c483a8d6417901cb55947) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
