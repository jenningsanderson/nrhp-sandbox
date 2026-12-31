---
nrhp_ref: '72000113'
name: Old Red Mill and Mill House
state: vermont
county: Chittenden
city: Jericho
address: VT 15
gers_id: c04c3a04-422a-4ae9-a057-f3ceb4cc794b
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Fix lands: red
  mill mass with ell, wheel house and stone first floor differentiated. Remaining: central and two further
  cupolas nearly absent vs photo, diamond stamped-metal walls/roof and board-and-batten ell not differentiated
  (all flat red), 12/12 sash clustered. No regression.'
lon: -72.99949849375
lat: 44.504691825
eave_height_m: 9.4
total_height_m: 15.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000113.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000113.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000113
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Fix lands: red
    mill mass with ell, wheel house and stone first floor differentiated. Remaining: central and two further
    cupolas nearly absent vs photo, diamond stamped-metal walls/roof and board-and-batten ell not differentiated
    (all flat red), 12/12 sash clustered. No regression.'
  sculptor_agent: null
  judge_agent: independent judge (judge-chittenden-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3
  - 2.5
footprint_problem: none; point-in footprint, ell/wheel house merged in outline
sculpt: sculpt.py
anchor:
  lon: -72.99949849375
  lat: 44.504691825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000008d8ef51ef83f52c04e7e8b4e96404640c9f1f917f73f52c066924726964046405e9ac706f73f52c065d4c62297404640f9d7f2caf53f52c02aea27f796404640059db580f53f52c00a078c3f9b40464034bff5bcf63f52c045f12a6b9b404640f3e670adf63f52c01581fb4b9c404640f3599e07f73f52c0fd3e2d509c4046404c01c4b8f63f52c09c3ef152a040464004328518f93f52c0d756a2a2a04046403f4a3668f93f52c0215dc7139c4046400f6a7528f93f52c0bc218d0a9c404640d4090d69f93f52c03065e0809640464086f99749f93f52c0b3e7d77b964046408c159051f93f52c0075cfc129640464093aaed26f83f52c00d33d9e4954046408d8ef51ef83f52c04e7e8b4e96404640
  bbox:
  - -72.9995978
  - 44.5045744
  - -72.9993593
  - 44.5049022
publishable: false
---

# 72000113 — Old Red Mill and Mill House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round). **Stage-3 judge HELD; stage-5 fix applied,
pending independent re-judge; no new score claimed.**

## Evidence

- 1856/1885 Old Red Mill, main block + ell 3 stories, wheel house 1-story shed, central cupola + 2 more cupolas, stone first floor, diamond stamped-metal upper walls/roof, board-and-batten ell, 12/12 sash.
- Materials: nomination Text/Photos PDFs linked in front matter (fetched
  sequentially 2026-12-30, cache-first; some Photos PDFs not digitized and
  some newer Text PDFs not digitized — noted in footprint problem/evidence
  where applicable, with published nomination summaries used instead).

## Match decision

Chosen c04c3a04 score 90.0, dist 0.0m, area 497m2; evidence ['point-in-footprint', 'dist 0.0m']. Rejected neighbours: 586f5630 (13, 27m), f0505177 (6, 34m). Anchor = footprint ring vertex-mean (-72.99949849375, 44.504691825), never
the NRHP point ([-72.99954567999998, 44.50475003400004]). Identity: confident.
Footprint problem: none; point-in footprint, ell/wheel house merged in outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation (frame u at 85°,
   front facade N side) and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence):
   bay layout as rebuilt in the stage-5 fix round below.
3. Materials/refinement: board texture, wall [0.52, 0.2, 0.16], roof [0.52, 0.2, 0.16];
   eave 9.4 m, roof ridge 13.6 m, overall 15.8 m incl. tower/cupola.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks; complex/internal partitions inferred where noted above.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.00/5** (massing_roof 2, openings_bays 2, features 2, materials_color 1.5, footprint_fit 2.5).
Largest discrepancy: Main block, ell and wheel house merged into one long gable mass; central cupola squat and two further cupolas absent, stone first floor, diamond stamped-metal upper walls/roof and board-and-batten ell all render beige with only the roof red, 12/12 sash are white slits.

Stage-5 changes, addressing that discrepancy first: Merged mass subdivided into main mill block, board-and-batten ell and 1-story shed wheel house; all three cupolas modelled (centre main, ell, and second main) with hip caps and finials; stone first floor read as a light trim band, diamond stamped-metal upper walls/roof in saturated red; 12/12 sash widened/regularised over three floors, white slits replaced by dark glass.
Common fixes where applicable: regularised/widened sash with dark glass accent (not pale/green/red X slits), stone foundation bands in light trim, chimneys narrower and seated (not oversize stacks), porch posts stouter with fascia/rail/brackets. Identity/footprint flags from the judge are retained
unchanged: confident (point-in footprint, merged outline); footprint problem: none; point-in footprint, ell/wheel house merged in outline.

Regression/detail pass vs stage 3: documented massing, footprint rooting and
regular bay rhythm retained or restored as described above; no unevidenced
complexity added beyond the nomination evidence / judge discrepancy, and
template artefacts not in the evidence were removed where present.
`sculpt.py` is a clean standalone final model (single `build()`, no stage
parameter, no unused stage/bay parameters); `candidate.gltf` verified
identical to `rounds/stage-5.gltf` (md5 2799b353d82b5665747c6b1f90233162) by a no-arg
`python3 sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
