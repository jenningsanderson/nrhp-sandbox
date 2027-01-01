---
nrhp_ref: 12000242
name: Fuller, Granville, House
state: colorado
county: adams
city: Aurora
address: 2027 Galena St.
gers_id: 1502c009-d03e-4d86-99de-fd7b10d2dfd7
overture_version: 2
status: finished
held_reason: null
lon: -104.86962263000001
lat: 39.74805037
eave_height_m: 6.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000242.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000242.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000242
sculpt: sculpt.py
anchor:
  lon: -104.86962263000001
  lat: 39.74805037
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000045813e91a7375ac00e7162fec0df434039605793a7375ac04a89134ec1df4340fdce4076a8375ac0d310fa3ec1df43403f90bc73a8375ac0033972eec0df434062c2c30fa9375ac0083e61e4c0df4340c1cafcfea8375ac07b754474bedf4340ceee7f36a8375ac033afd980bedf4340c2cd9838a8375ac04548ddcebedf43402252d32ea6375ac0f27794efbedf4340cf6a813da6375ac097265b13c1df434045813e91a7375ac00e7162fec0df4340
  bbox:
  - -104.8696937
  - 39.7479997
  - -104.869518
  - 39.7480867
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 12000242 — Fuller, Granville, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read (84pp photos embedded; Photos placeholder))

Two-story Queen Anne brick house stucco scored to resemble ashlar, grey-blue, front-gabled rectangular asymmetrical plan. East main facade full-width shallow hipped-roof open porch, inset northeast corner entrance, paired one-over-one sash south bay rusticated rhyolite sills, dogtooth bands, arched window under porch ceiling, fishscale-shingle front gable six-light window. South side two-story projecting bay with steep conical roof, windows each larger bay side both floors.

## Match decision

Named Fuller House score 48.9 at 8.8 m. Nearer 572 m² candidate rejected as merged neighbouring complex.
Chosen GERS `1502c009-d03e-4d86-99de-fd7b10d2dfd7` v2, score 48.9, dist 8.8 m,
area 116 m², sources OpenStreetMap, Microsoft ML Buildings, Overture height 4.602586269378662.
Anchor = footprint ring vertex-mean (-104.86962263000001, 39.74805037), never the NRHP point [-104.86957188399998, 39.74793354500008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 14.8×9.3 m block (u at 2.3°, front E), front-gable 2-story block + south conical bay.
2. Openings/features: paired sash, arched porch window, gable window.
3. Refinement: full-width porch, dogtooth bands.

Heights eave 6.0 m / total 9.6 m — Eave 6.0m/total 9.6m photo/text; Overture 4.60m low.
Gaps/inference: Bay facet geometry approximated cylinder+cone. Mapillary not used.

## Judge reviews

# Independent judge — adams/12000242

Judge did not sculpt this building. Compared candidate.gltf render (pipeline/render_gltf_png.py) against README Section 7 evidence and NPS photos cache where available.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 4/3/4/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Grey-blue ashlar stucco and dogtooth/fishscale detail pale/generic; conical bay approximated.
footprintProblem: none
Pass bar: mean>=3.5, no category<3, footprint>=3.
