---
nrhp_ref: '15000264'
name: San Jose Hall
state: new-mexico
county: santa_fe
city: Galisteo
address: 5637 NM 41
gers_id: 397bb86f-54d2-4bfc-915b-e8e813134e61
overture_version: 3
status: finished
held_reason: null
lon: -105.94691018333333
lat: 35.396068383333336
eave_height_m: 4.4
total_height_m: 4.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000264.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000264.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000264
sculpt: sculpt.py
anchor:
  lon: -105.94691018333333
  lat: 35.396068383333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000212c19b69c7c5ac0ce0e023cb3b24140866753bf9c7c5ac0f937c368b1b24140fabe130e987c5ac01c565d2cb1b241407d410b09987c5ac0514f7a3ab2b241405fe34405987c5ac05d6dc5feb2b241404508347d9b7c5ac0c2d6112cb3b24140212c19b69c7c5ac0ce0e023cb3b24140
  bbox:
  - -105.9470671
  - 35.3960319
  - -105.9467786
  - 35.3960948
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: ff6112fc-cf3b-49d9-8363-6da8b9170bd1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 15000264 — San Jose Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

c.1905 adobe flat-roof rectangular hall 22x80ft, mud plaster over adobe, brick dentil-cornice parapet (four courses, oblique dentil row), five tin canales north, east front double wood-panel doors flanked by windows with concrete steps, large original 2/2 double-hung sash windows along north/south elevations, stage west end inside. Text-embedded photos viewed (window, side elevation, interior); Photos PDF not digitized.

Nomination availability: Text digitized and read (Section 7, photos embedded and viewed); Photos PDF not digitized (placeholder page). Mapillary not used.

## Match decision

Chosen GERS `397bb86f-54d2-4bfc-915b-e8e813134e61` v3, score 90.0, dist 0.0 m,
area 163 m², sources OpenStreetMap, Microsoft ML Buildings.
Chosen top GERS, score 90.0 point-in-footprint, named 'Duende Gallery' (current use), 163m2 / 26x7m matching 80x22ft (24.4x6.7m). No reassignment.
Anchor = footprint ring vertex-mean (-105.94691018333333, 35.396068383333336), never the NRHP point
(-105.94697299999996, 35.396048000000064).

## Model / stages / palette / heights

1. Massing: Long rectangular adobe hall, flat roof. Envelope 25.1×6.7 m at 0° in footprint frame, centre offset (-1.1,-0.6) from anchor.
2. Openings/features: 2/2 sash rows north/south, east double doors.
3. Refinement: Brick dentil band, canales, entry steps.

Heights eave 4.4 m / total 4.8 m: Height 10ft rear to 14.5ft front (grade) from Section 7; modelled 4.4m parapet.
Gaps/inference: Grade slope not modelled; interior bancos/stage omitted.

## Judge reviews

# Independent judge — 15000264 San Jose Hall (santa_fe, New Mexico)

Judge did not sculpt this model. Compared candidate render (`15000264-render.png` in judge-nm11, 4 azimuths az35/125/215/305; candidate hash-identical to rounds/stage-3.gltf) against nomination evidence in cache-nm11 (Text/Photos PDFs and extracted photo pages where digitized; not-digitized/secondary cases noted in critique) and README match evidence (sculptor claims treated as unverified). Materials checked in glTF: wall is texture-only with no baseColorFactor (renders beige; texture average checked separately), roof/trim/accent use baseColorFactor.

Final scores: 4/3.5/3.5/3/4 = 3.60
Verdict: PASS
Largest discrepancy: Brick dentil-cornice parapet and large 2/2 sash are simplified bands/panels
footprintProblem: none

Scores are massing/openings/features/materials/footprint, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint >= 3.

## Critique
Rectangular 22x80 ft hall proportions, east double doors with steps, side sash rows and five north canales all register; 163 m2 point-in footprint matches documented size. Mud-plaster texture is plausible; dentil row and sash division are token but the building is identifiable in every azimuth.
