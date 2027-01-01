---
nrhp_ref: '83002129'
name: Adams Woodframe Grain Elevator
state: oklahoma
county: texas
city: Adams
address: N of OK 3
gers_id: 29e3d90f-4814-4b15-8e7a-1917f06a5e15
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -101.07344355
lat: 36.75731835
eave_height_m: 14.5
total_height_m: 21.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002129.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002129.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002129
sculpt: sculpt.py
anchor:
  lon: -101.07344355
  lat: 36.75731835
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006812abf5b44459c03dd92846f1604240df8ac404b54459c09e770888ee604240ab9a7ba3b14459c0e50f6157ee60424034226294b14459c085718115f16042406812abf5b44459c03dd92846f1604240
  bbox:
  - -101.0735485
  - 36.7572736
  - -101.0733386
  - 36.7573631
publishable: false
footprint_problem: wrong-building
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002129 — Adams Woodframe Grain Elevator

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting judge; identity_held assumptive nearest. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed in cache-ok4-4)

1926 Adams Tex-Co wood-frame elevator, corrugated metal siding/roof, ~70 ft high 25 ft square, horizontal support beams 3-4 ft apart to stepped gable roof; east (rail) single door, loading spout, two loft windows stacked; south two single-story sheds (storage double sliding door, larger unloading double swinging door) and boarded loft windows; west like east sans spout; north double sliding unloading door, four windows. Photos: tall stepped headhouse, TEX-CO lettering (not modelled), sheds at base.

## Match decision

Chosen GERS `29e3d90f-4814-4b15-8e7a-1917f06a5e15` v4, score 20.0, dist 20.0 m,
area 170.4 m², sources Microsoft ML Buildings. score20.0 dist20.0 area170.4, nearest<=25m assumptive, identity_held; 18.8x9.8m includes sheds vs 7.6m square core.
Anchor = footprint ring vertex-mean (-101.07344355, 36.75731835), never the NRHP point
(-101.07312330999997, 36.75723539000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.8×9.8 m block on footprint axes
   (u at 0°, centre offset 0,0), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 14.5 m / total 21.3 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

Stage 5 fix: TEX-CO sign panel with letter blocks, stepped loading spout, corrugated ribs, enlarged loading door. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 83002129 Adams Woodframe Grain Elevator
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-4 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: assumptive nearest identity_held (score 20, 20m, footprint incl sheds vs 25ft square); TEX-CO lettering absent, loading spout/beams simplified
footprintProblem: wrong-building
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Tall wood-frame elevator with stepped gable headhouse, horizontal beams, base sheds and loft windows matches photo form; corrugated metal pale. Identity risk dominates.
Regression/detail check: Loft windows regular stacked, sheds present, no spurious dormers/chimney; signage blank.

## Re-judge (stage-5 fix, separate judge)
Final scores: 4/3/3.5/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: assumptive nearest identity_held (score 20, 20m, footprint incl sheds vs 25ft square); TEX-CO lettering absent, loading spout/beams simplified
footprintProblem: wrong-building
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (TEX-CO sign panel with letter blocks, stepped loading spout, corrugated ribs, enlarged loading door). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
