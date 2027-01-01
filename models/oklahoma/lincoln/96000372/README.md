---
nrhp_ref: '96000372'
name: Chandler High School
state: oklahoma
county: lincoln
city: Chandler
address: 515 Steele Ave.
gers_id: c902ea3b-5d10-497c-9e21-cdb2b2ad93df
overture_version: 2
status: finished
held_reason: null
lon: -96.88251575
lat: 35.7051795
eave_height_m: 4.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000372.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000372.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000372
sculpt: sculpt.py
anchor:
  lon: -96.88251575
  lat: 35.7051795
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007100fdbe7f3858c083c0caa145da41407100fdbe7f3858c0bc0512143fda41404a09c1aa7a3858c0bc0512143fda41404a09c1aa7a3858c01f12bef737da4140b727486c773858c01f12bef737da4140b727486c773858c02ac6f99b50da4140034356b77a3858c02ac6f99b50da4140034356b77a3858c083c0caa145da41407100fdbe7f3858c083c0caa145da4140
  bbox:
  - -96.882797
  - 35.704833
  - -96.882289
  - 35.705585
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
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

# 96000372 — Chandler High School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

WPA Chandler High School T-shaped one/two-story, center two-story wings one-story, polychromatic native limestone, ribbon windows, two white cast belt courses, primary entrance center, side entry porches (photo).

## Match decision

Chosen GERS `c902ea3b-5d10-497c-9e21-cdb2b2ad93df` v2. score 90.0 dist 0.0m. Overture height 4.1252899169921875.
Anchor = footprint ring vertex-mean (-96.88251575, 35.70517950), never the NRHP point
(-96.88237974799995, 35.70518027000003).
Frame u at 0.0deg, model rect u 2.3..20.4 v -38.3..44.8, front E.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, flat roof, eave 4.6 m / total 9.2 m.
2. Openings/features: 10 front bays, 5 side bays, 1 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.68, 0.58, 0.46, 1] ROOF [0.44, 0.42, 0.4, 1] ACCENT [0.88, 0.85, 0.78, 1] texture stone.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 96000372 Chandler High School
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/4/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: WPA Chandler High School T-shaped one/two-story, center two-story wings one-story, polychromatic native limestone, ribbon windows, two white cast belt courses, primary entrance center, side entry porches (photo). Model: 1. Massing: footprint-rooted block, flat roof, eave 4.6 m / total 9.2 m. 2. Openings/features: 10 front bays, 5 side bays, 1 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.68, 0.58, 0.46, 1] ROOF [0.44, 0.42, 0.4,  Match: Chosen GERS `c902ea3b-5d10-497c-9e21-cdb2b2ad93df` v2. score 90.0 dist 0.0m. Overture height 4.1252899169921875. Anchor = footprint ring vertex-mean (-96.88251575, 35.70517950), never the NRHP point (-96.88237974799995, 35.70518027000003). Frame u at 0.0deg, model rect u 2.3..20.4 v -38.3..44.8, fro Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (19 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
