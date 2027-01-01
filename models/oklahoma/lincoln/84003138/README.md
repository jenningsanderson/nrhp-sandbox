---
nrhp_ref: '84003138'
name: ZCBJ Lodge No. 46
state: oklahoma
county: lincoln
city: Prague
address: S. Barta Ave.
gers_id: d854cc98-41dc-4c70-9abc-88db7fe5076a
overture_version: 4
status: finished
held_reason: null
lon: -96.68363925
lat: 35.47751737
eave_height_m: 6.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003138.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003138.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003138
sculpt: sculpt.py
anchor:
  lon: -96.68363925
  lat: 35.47751737
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cb3049c0c32b58c05475ea2521bd4140b4d771b2c32b58c015ac71361dbd4140bd5065bdbd2b58c009d0a56e1dbd4140d4a93ccbbd2b58c0b3d9475d21bd4140cb3049c0c32b58c05475ea2521bd4140
  bbox:
  - -96.6838227
  - 35.477454
  - -96.6834558
  - 35.4775807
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

# 84003138 — ZCBJ Lodge No. 46

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1917 two-story red brick ZCBJ Lodge, hip roof straight stack chimney, parapet front/east with arched central crest, east six 1/1 sash semi-elliptical arches, round-arch double door five header rows, five concrete steps, south paired windows fanlights (photo).

## Match decision

Chosen GERS `d854cc98-41dc-4c70-9abc-88db7fe5076a` v4. score 38.5 dist 1.5m. Overture height 3.8784019947052.
Anchor = footprint ring vertex-mean (-96.68363925, 35.47751737), never the NRHP point
(-96.68344184699998, 35.47755657500005).
Frame u at 0.0deg, model rect u -16.63..16.63 v -7.01..7.0, front E.

## Model / stages / palette / heights

1. Massing: footprint-rooted block, hip roof, eave 6.8 m / total 9.4 m.
2. Openings/features: 3 front bays, 6 side bays, 2 story/stories per Section 7/photos.
3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled.

WALL [0.56, 0.3, 0.24, 1] ROOF [0.38, 0.36, 0.34, 1] ACCENT [0.84, 0.79, 0.68, 1] texture brick.
Gaps/inference flagged in held_reason/match above; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 84003138 ZCBJ Lodge No. 46
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok6-5 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1917 two-story red brick ZCBJ Lodge, hip roof straight stack chimney, parapet front/east with arched central crest, east six 1/1 sash semi-elliptical arches, round-arch double door five header rows, five concrete steps, south paired windows fanlights (photo). Model: 1. Massing: footprint-rooted block, hip roof, eave 6.8 m / total 9.4 m. 2. Openings/features: 3 front bays, 6 side bays, 2 story/stories per Section 7/photos. 3. Refinement: documented porch/tower/chimney/parapet/signage features in sculpt.py; lettering not modelled. WALL [0.56, 0.3, 0.24, 1] ROOF [0.38, 0.36, 0.34, 1] Match: Chosen GERS `d854cc98-41dc-4c70-9abc-88db7fe5076a` v4. score 38.5 dist 1.5m. Overture height 3.8784019947052. Anchor = footprint ring vertex-mean (-96.68363925, 35.47751737), never the NRHP point (-96.68344184699998, 35.47755657500005). Frame u at 0.0deg, model rect u -16.63..16.63 v -7.01..7.0, fro Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (40 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
