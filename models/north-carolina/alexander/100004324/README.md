---
nrhp_ref: '100004324'
name: Taylorsville Milling Company Roller Mill
state: north-carolina
county: alexander
city: Taylorsville
address: 53 Second Ave. North
gers_id: 89fcb56f-f418-4906-a7d4-0933d6637343
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -81.1728283
lat: 35.92427315
eave_height_m: 9.2
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004324.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004324.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004324
sculpt: sculpt.py
anchor:
  lon: -81.1728283
  lat: 35.92427315
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000bc2cbc20d4b54c0fa9d81ec50f64140638b93b1104b54c09bd7c7f951f641405667107a114b54c02c34c63d4cf64140ff9d488b0e4b54c08cfa7f304bf641400bc2cbc20d4b54c0fa9d81ec50f64140
  bbox:
  - -81.1729417
  - 35.9241696
  - -81.1727149
  - 35.9243767
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 77ab2823-cb50-4bfe-b96d-a422043dae6e ncA
  judge_agent: dd416701-3708-4e80-8337-67aa9f04ec3c J1 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004324 — Taylorsville Milling Company Roller Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text PDF in cache-shared is the real 3.9MB nomination; Section 7 extracted/read (Photos placeholder, no photos viewed): 1902 three-story heavy-timber main block, shed-roofed loading dock spanning east elevation (square posts, railing, center steps, lattice below), one-story west wing (1924-38 office) and south wing (1902 grist + mid-20c east office), corrugated-sheet-metal siding extensively rusted on main block over wide horizontal boards, standing-seam metal roof, random-course stone foundation, black-stenciled A & M Feed Service sign between east 2nd/3rd stories, multipane wood sash: east 4/4s + 4 small square 3rd-story, north 2/2s + 6/6, west covered 2nd + 3 small 3rd, south gable single 2/2, horizontal-board doors. Footprint is a plain rectangle including wings, so main/west/south partition inside it is approximated; dock projects east of footprint as documented.

## Match decision

Chosen GERS `89fcb56f-f418-4906-a7d4-0933d6637343` v4, score 90.0, dist 0.0 m,
area 328.8 m², sources Microsoft ML Buildings. score 90.0 point-in-footprint, dist 0.0m, area 328.8m2, margin 76.7 over next (13.3). Identity strong, not identity_held. Footprint likely merges main block + wings.
Anchor = footprint ring vertex-mean (-81.1728283, 35.92427315), never the NRHP point (-81.17282899999998, 35.92428700000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted form on footprint axes (u at -12.4°), roof per evidence.
2. Openings/features: bay rhythm, doors and windows per Section 7 / substitute text.
3. Refinement: cornice/bands, porch/dock/steps, chimneys/flues as documented; ornament simplified.

Main eave 9.2m, gable ridge 11.6m inferred three stories; wings ~3.4m. Overture height 5.73m not used (below 3-story main block). Palette wall [0.48, 0.42, 0.38, 1], roof [0.52, 0.5, 0.48, 1], accent [0.18, 0.19, 0.2, 1], texture metal.
Gaps/inference flagged above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — alexander/100004324

Scores: 3/3/3.5/2.5/3 = 3.0
Verdict: HELD
Largest discrepancy: plain rectangular merged footprint forces an invented main/west/south-wing partition, and grey-brown walls miss the extensively rusted corrugated metal
footprintProblem: wrong-shape

Massing/roof: three-storey gabled main block with one-storey west/south shed wings is plausible, but partition inside rectangle and wing roof forms are guessed; render wings dominate. Openings/bays: east four bays plus small third-storey windows and south gable sash present, doors overlap window bays, north first floor and most wing openings missing/blank. Features: east loading dock with posts/rail/steps and sign band present, but sign is a blank black band with no 'A & M Feed Service' lettering; lattice below dock absent. Materials/color: metal texture claimed but palette is neutral grey-brown, not rusted corrugated sheet over boards; stone foundation only a band. Footprint fit: point-in-footprint identity strong, but rectangle merges main block and wings so shape/partition fit is only adequate.

Evidence quality: text-only for this judge (README/sculpt.py evidence summary from substitute nomination text; NPS photos not digitized/not viewed, no real photos, no Mapillary). Confidence is therefore capped; unseen elevations, exact colors, heights and some bay counts are inference. Render viewed: render.png via pipeline/render_gltf_png.py (isometric painter render; wall texture not shown, some openings occluded by sorting, so code was checked alongside render).
Judge independence: NC independent judge J1, did not sculpt this model; local only, no GitHub. Sculpt.py/README/index not edited.
Regression/detail check: east windows regular; no dormers/chimneys/signage lettering - blank sign band is the main detail defect, dock silhouette correct in kind.
