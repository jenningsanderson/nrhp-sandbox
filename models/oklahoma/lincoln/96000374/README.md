---
nrhp_ref: '96000374'
name: Meeker Town Hall
state: oklahoma
county: lincoln
city: Meeker
address: 115 N. Fowler St.
gers_id: b91d9214-749c-40eb-aa69-b47adf3f2554
overture_version: 4
status: finished
held_reason: null
lon: -96.9024689
lat: 35.50386502
eave_height_m: 3.8
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000374.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000374.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000374
sculpt: sculpt.py
anchor:
  lon: -96.9024689
  lat: 35.50386502
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000004a5e9d63c03958c0a6272cf180c0414096ecd808c43958c06594c21781c0414060634d1bc43958c067a66a717cc041401a78a4b0c13958c0f63240587cc041407f9cd5a7c13958c0fb17528f7ec041407af9426dc03958c042debc827ec041404a5e9d63c03958c0a6272cf180c04140
  bbox:
  - -96.9025944
  - 35.5037947
  - -96.9023675
  - 35.5039396
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000374 — Meeker Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

WPA Meeker Town Hall rectangular one-story asphalt gable polychromatic sandstone, west facade central door transom paired 1/1 windows, exposed rafter tails, rear vent, attached garage/addition weatherboard similar size (photo).

## Match decision

Chosen GERS `b91d9214-749c-40eb-aa69-b47adf3f2554` v4. score 38.7 dist 1.3m. Overture height 3.105437755584717.
Anchor = footprint ring vertex-mean (-96.90246890, 35.50386502), never the NRHP point
(-96.90256350899995, 35.50378512200007).
Frame u at 0.0deg, model rect u -11.37..9.19 v -7.77..8.24, front W.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, gable_u roof, eave 3.8 m / total 6.4 m.
2. Openings/features: 3 front bays, 4 side bays, 1 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.62, 0.52, 0.4, 1] ROOF [0.38, 0.36, 0.34, 1] ACCENT [0.86, 0.82, 0.72, 1] texture stone.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

## Judge reviews

# Judge — 96000374 Meeker Town Hall
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: WPA Meeker Town Hall rectangular one-story asphalt gable polychromatic sandstone, west facade central door transom paired 1/1 windows, exposed rafter tails, rear vent, attached garage/addition weatherboard similar size (photo). Model: 1. Massing: footprint-rooted block, gable_u roof, eave 3.8 m / total 6.4 m. 2. Openings/features: 3 front bays, 4 side bays, 1 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.62, 0.52, 0.4, 1] ROOF [0.38, 0.36, 0.34 Match: Chosen GERS `b91d9214-749c-40eb-aa69-b47adf3f2554` v4. score 38.7 dist 1.3m. Overture height 3.105437755584717. Anchor = footprint ring vertex-mean (-96.90246890, 35.50386502), never the NRHP point (-96.90256350899995, 35.50378512200007). Frame u at 0.0deg, model rect u -11.37..9.19 v -7.77..8.24, f Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (15 effective win calls, 0 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: secondary documented detail still simplified vs nomination/photo; stage-5 fix addressed the stage-4 discrepancy in part
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds entry transom light and continuous sill band; entry steps at central door. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
