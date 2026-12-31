---
nrhp_ref: '87001344'
name: US Custom House
state: arizona
county: santa_cruz
city: Nogales
address: Jct. of International and Terrace Sts.
gers_id: be9661e5-5759-4079-86c1-6567fbc0b252
overture_version: 1
status: finished
held_reason: null
lon: -110.94333822
lat: 31.33309437
eave_height_m: 7.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001344.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001344.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001344
sculpt: sculpt.py
anchor:
  lon: -110.94333822
  lat: 31.33309437
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000c0bff7ed5abc5bc07ac8940f41553f40a852b3075abc5bc067ea1ad24d553f40fc427eec64bc5bc0ebf18cc756553f40ba394b7f65bc5bc0ea807fa54e553f40679ab0fd64bc5bc0a835cd3b4e553f4008ee9b5665bc5bc0e6a7dd5449553f40e78bbd175fbc5bc01fb9da2f44553f4082f1c28c5fbc5bc0cf763bb13d553f40c4002e6d5dbc5bc058d647f13b553f40c4002e6d5dbc5bc0280af4893c553f406bd26d895cbc5bc017e7b9cf3b553f404eea70195cbc5bc067cd340642553f40c0bff7ed5abc5bc07ac8940f41553f40
  bbox:
  - -110.9436949
  - 31.3329439
  - -110.942995
  - 31.3333554
publishable: true
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 87001344 — US Custom House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence
US Custom House 2 stories 130x100ft brick, hip Mexican clay tile roof, 6/6 steel windows, arcade below 2nd level, unique cupola; photo arched arcade front, tile hip, octagonal cupola, 1-story wing left. Footprint 1637m2 includes wing/arcade; modelled main block + wing on modelled walls. Nomination Text + Photos PDFs fetched to cache-az2-1, Section 7/form read, photos viewed (rendered pages). Mapillary not used — NPS evidence sufficient / identity from match.

## Match decision
Chosen GERS `be9661e5-5759-4079-86c1-6567fbc0b252` v1, score 58.1, dist 1.9 m, area 1636.9 m², margin 28.9, sources ['OpenStreetMap'], evidence ['dist 1.9m', "name-sim 0.80 'US Customs'"]. Anchor = footprint ring vertex-mean (-110.94333822, 31.33309437), never NRHP point [-110.94303953599996, 31.33324516600004]. Held/identity: awaiting judge; name US Customs score58.1 dist1.9m, footprint larger than main block.

## Model / stages / palette / heights
1. Massing: modelled block 42×22 m on footprint axes (u -13.4°, front +v, centre offset 0,0), roof per evidence.
2. Openings/features: explicit bay rhythm on modelled walls F/Bk/Lf/Rt (not footprint bbox).
3. Refinement: parapet/cornice/porch/tower/chimney/signage panel as documented; lettering not modelled.
Heights eave 7.6 m / total 10.4 m from form/photo proportion (inference where form silent). Palette wall [0.88, 0.8, 0.68, 1] roof [0.58, 0.3, 0.2, 1] accent [0.3, 0.26, 0.22, 1], texture stucco. Unseen elevations follow documented rhythm — flagged inference.

## Judge reviews

# Judge — 87001344 (independent, az2-1 Santa Cruz)

Scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: matched footprint (1,637 m2) is larger than the main block, absorbing arcade and wing, so plan fit is approximate
footprintProblem: too-big

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Evidence: nomination Text Section 7/form and Photos from cache-az2-1 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt.py opening/feature specification for elevations not facing the render camera.

Critique: Two-storey hip tile roof, seven-arch ground arcade, upper windows, octagonal cupola and one-storey arched wing capture the Custom House identity from the photo. Awnings, arcade depth/shadow and brick/stucco distinction are simplified; cupola proportions are plausible.

Regression/detail check: Cupola is a cupola, not a spire; arcade arches are regular as built; no invented signage.
