---
nrhp_ref: '79002014'
name: Blacksmith's House
state: oklahoma
county: osage
city: Pawhuska
address: 210 W. Main St.
gers_id: e9856cdc-a21b-4154-b03c-4d9514deac5d
overture_version: 4
status: finished
held_reason: null
lon: -96.34231844
lat: 36.66326366
eave_height_m: 5.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002014.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002014.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002014
sculpt: sculpt.py
anchor:
  lon: -96.34231844
  lat: 36.66326366
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000717bdd7de91558c02c0fd253e45442402aec585be71558c05c374a03e4544240ad293520e71558c01eb1cc11e8544240f4b8b942e91558c059c97d61e8544240717bdd7de91558c02c0fd253e4544240
  bbox:
  - -96.3423762
  - 36.6632084
  - -96.3422318
  - 36.6633417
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

# 79002014 — Blacksmith's House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: 1872 Blacksmith's House, oldest in Pawhuska, sandstone blocks varying shapes/sizes, front two-story central entrance window either side, three second-story windows half hidden by sloping roof eave, chimney at each end serving fireplace, one-story native stone room at back, new roof after 1973 fire.

## Match decision

Chosen GERS `e9856cdc-a21b-4154-b03c-4d9514deac5d` v4, score 38.6, dist 1.4 m,
area 160.5 m², sources ['Microsoft ML Buildings']. score 38.6 dist 1.4m area 160.5m2 extents 13.8x11.7m, margin 10.5.
Anchor = footprint ring vertex-mean (-96.34231844, 36.66326366), never the NRHP point
(-96.34237128699999, 36.66335158000004). Identity: identity ok.

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.8×11.7 m block on footprint axes
   (u at 84.7°, front at -v), roof form per evidence (gable_u).
2. Openings/features: bay rhythm (3 front / 3 side bays,
   2 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.62, 0.55, 0.45, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.2, 0.2, 0.22, 1] texture stone.
Heights eave 5.2 m / total 7.4 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

## Judge reviews

# Judge — 79002014 Blacksmith's House
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: 1872 Blacksmith's House, oldest in Pawhuska, sandstone blocks varying shapes/sizes, front two-story central entrance window either side, three second-story windows half hidden by sloping roof eave, chimney at each end serving fireplace, one-story native stone room at back, new roof after 1973 fire. Model: 1. Massing: footprint-rooted 13.8×11.7 m block on footprint axes (u at 84.7°, front at -v), roof form per evidence (gable_u). 2. Openings/features: bay rhythm (3 front / 3 side bays, 2 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in scu Match: score 38.6, dist 1.4 m, area 160.5 m², sources ['Microsoft ML Buildings']. score 38.6 dist 1.4m area 160.5m2 extents 13.8x11.7m, margin 10.5. Anchor = footprint ring vertex-mean (-96.34231844, 36.66326366), never the NRHP point (-96.34237128699999, 36.66335158000004). Identity: identity ok. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
