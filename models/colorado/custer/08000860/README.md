---
nrhp_ref: 08000860
name: Wetmore Post Office
state: colorado
county: custer
city: Wetmore
address: 682 Co. Rd. 395
gers_id: 21f3f185-639c-4a28-9845-8b6b5106100f
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.0848515
lat: 38.236692825
eave_height_m: 3.6
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000860.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000860.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000860
sculpt: sculpt.py
anchor:
  lon: -105.0848515
  lat: 38.236692825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000eb877da76e455ac06d09af134d1e434026b49bcf6f455ac0eab4c93c4d1e43403e3b850170455ac051723dc0491e4340c20e08196d455ac06325e659491e43404b96ee096d455ac0575d876a4a1e43407b8db85b6d455ac0e6176f754a1e4340c82a00216d455ac0374cd98e4e1e4340d933958f6e455ac019332ec14e1e4340eb877da76e455ac06d09af134d1e4340
  bbox:
  - -105.0849613
  - 38.2366135
  - -105.0847802
  - 38.2367784
publishable: false
footprint_problem: footprint 214m2 vs text 224m2, L-plan not in outline
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000860 — Wetmore Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting independent judge; L-plan simplified to footprint rectangle. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1885 one-story stuccoed wood-frame false-front post office/residence, 2410 sq ft L-plan, intersecting gable + shed extensions, corrugated metal roof, stone foundation, concrete porch with steps/rails, faux-ashlar scored stucco below windows. Photo 1 viewed: white false front, porch awning.

## Match decision

Chosen GERS `21f3f185-639c-4a28-9845-8b6b5106100f` v3, score 55.0, dist 10.0 m,
area 214.4 m², name Wetmore Post Office, sources ['OpenStreetMap', 'Microsoft ML Buildings']. named candidate score55 dist10m.
Anchor = footprint ring vertex-mean (-105.0848515, 38.236692825), never the NRHP point [-105.08467721999995, 38.236711738000054].

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.6×17.5 m block on footprint axes (u at 175.0°,
   front at +v), gable_v roof, eave 3.6 m / total 5.2 m.
2. Openings/features: 3 front bays, 1 floor(s), features: falsefront porch chimney.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.92, 0.9, 0.85, 1] roof [0.35, 0.35, 0.38, 1],
   texture stucco. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 08000860 Wetmore Post Office

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 2.5/3/3/3.5/3 = 3.00
Verdict: HELD
Largest discrepancy: Roof/massing: single oversized dark gable-hip plane dominates; intersecting-gable + shed-extension L-plan and modest false-front proportions in photo/text are lost, porch awning reads as two floating slabs.
footprintProblem: L-plan not in outline; footprint 214m2 vs text 224m2, area close but plan shape simplified to rectangle
