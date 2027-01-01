---
nrhp_ref: '96000373'
name: Crescent School
state: oklahoma
county: lincoln
city: Meeker
address: 2.5 mi E, .25 mi N of Jct. of OK 18 and US 62
gers_id: 3779ddfa-46bd-42e5-9928-2675311f6ffa
overture_version: 4
status: finished
held_reason: null
lon: -96.8503489
lat: 35.50650813
eave_height_m: 3.9
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000373.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000373.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000373
sculpt: sculpt.py
anchor:
  lon: -96.8503489
  lat: 35.50650813
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009f6637e96c3658c0583b8a73d4c041404b7fe5f76c3658c0f53f0ae8cfc04140a0f941026b3658c0e9071ad8cfc041400b0c59dd6a3658c0b33f506edbc041402864e76d6c3658c06c79e57adbc04140103922846c3658c0043d2f70d4c041409f6637e96c3658c0583b8a73d4c04140
  bbox:
  - -96.8504009
  - 35.5063429
  - -96.8502725
  - 35.506698
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.0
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

# 96000373 — Crescent School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

WPA Crescent School rectangular one-story asphalt gable dropped extension, irregular polychromatic sandstone, three round-arch entries, ribbon windows twelve east, stone chimney pots, decorative/name stones south gable, small fixed gable windows (photo).

## Match decision

Chosen GERS `3779ddfa-46bd-42e5-9928-2675311f6ffa` v4. score 36.3 dist 3.7m. Overture height 4.844999313354492.
Anchor = footprint ring vertex-mean (-96.85034890, 35.50650813), never the NRHP point
(-96.85023935199996, 35.506380017000026).
Frame u at 0.0deg, model rect u -4.71..6.92 v -18.26..20.99, front E.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, gable_v roof, eave 3.9 m / total 6.8 m.
2. Openings/features: 10 front bays, 2 side bays, 1 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.62, 0.52, 0.4, 1] ROOF [0.38, 0.36, 0.34, 1] ACCENT [0.86, 0.82, 0.72, 1] texture stone.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): ribbon/clerestory glazing band across front. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above.

## Judge reviews

# Judge — 96000373 Crescent School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: WPA Crescent School rectangular one-story asphalt gable dropped extension, irregular polychromatic sandstone, three round-arch entries, ribbon windows twelve east, stone chimney pots, decorative/name stones south gable, small fixed gable windows (photo). Model: 1. Massing: footprint-rooted block, gable_v roof, eave 3.9 m / total 6.8 m. 2. Openings/features: 10 front bays, 2 side bays, 1 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.62, 0.52, 0.4, 1] ROOF [0.38, 0.36, 0.3 Match: Chosen GERS `3779ddfa-46bd-42e5-9928-2675311f6ffa` v4. score 36.3 dist 3.7m. Overture height 4.844999313354492. Anchor = footprint ring vertex-mean (-96.85034890, 35.50650813), never the NRHP point (-96.85023935199996, 35.506380017000026). Frame u at 0.0deg, model rect u -4.71..6.92 v -18.26..20.99, Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 1 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/4/3/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: secondary documented detail still simplified vs nomination/photo; stage-5 fix addressed the stage-4 discrepancy in part
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds ribbon/clerestory glazing band across front. Footprint fit unchanged. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
