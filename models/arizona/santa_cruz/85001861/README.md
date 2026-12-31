---
nrhp_ref: '85001861'
name: Hotel Blanca
state: arizona
county: santa_cruz
city: Nogales
address: 701 Morley
gers_id: d9806455-96f3-49df-921b-a41ef6186f98
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.93423665
lat: 31.34042825
eave_height_m: 7.0
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001861.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001861.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001861
sculpt: sculpt.py
anchor:
  lon: -110.93423665
  lat: 31.34042825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c2e567d9c9bb5bc0d91df7521d573f406aba432fc8bb5bc0f5f6e7a221573f40fd56a137cbbb5bc006a799492f573f405682c5e1ccbb5bc0eacda8f92a573f40c2e567d9c9bb5bc0d91df7521d573f40
  bbox:
  - -110.93438
  - 31.3402912
  - -110.9340933
  - 31.3405653
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001861 — Hotel Blanca

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate).
Status held: stage-5 fix applied; awaiting re-judge (stage-3 judge scores in JUDGE.md).

## Evidence
1917 2-story cast-concrete stucco Hotel Blanca, flat corrugated-steel roof, pressed-metal cornice, 1/1 + French wood windows, corner storefront bay, wrought-iron balcony railings, offset entries each facade; photo: 5 arched upper bays, 3 balconies, display windows below. Documented 150x40ft but footprint 29x12.1m/350m2, modelled footprint-sized block. Nomination Text + Photos PDFs fetched to cache-az2-1, Section 7/form read, photos viewed (rendered pages). Mapillary not used — NPS evidence sufficient / identity from match.

## Match decision
Chosen GERS `d9806455-96f3-49df-921b-a41ef6186f98` v2, score 90.0, dist 0.0 m, area 350.4 m², margin 53.9, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean (-110.93423665, 31.34042825), never NRHP point [-110.93425730199999, 31.34050421300003]. Held/identity: awaiting judge; footprint smaller than documented 150ft length (identity point-in-footprint, footprint may be partial).

## Model / stages / palette / heights
1. Massing: modelled block 29×12.1 m on footprint axes (u -52.6°, front +v, centre offset 0,0), roof per evidence.
2. Openings/features: explicit bay rhythm on modelled walls F/Bk/Lf/Rt (not footprint bbox).
3. Refinement: parapet/cornice/porch/tower/chimney/signage panel as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): Reoriented to documented (l)150x(w)40ft: 12.2m front with 5 arched bays/3 balconies, 45.7m length extending rearward from footprint front end (footprint 29m partial, extension flagged); long side-wall rhythm added, wall darkened to cast-concrete/brick tone. Regression vs stage-3: same facade elements, no new ornament.
Heights eave 7.0 m / total 7.4 m from form/photo proportion (inference where form silent). Palette wall [0.72, 0.62, 0.52, 1] roof [0.45, 0.45, 0.47, 1] accent [0.25, 0.22, 0.2, 1], texture stucco. Unseen elevations follow documented rhythm — flagged inference.

## Judge reviews

# Judge — 85001861 (independent, az2-1 Santa Cruz)

Scores: 3/4/4/3/2 = 3.20
Verdict: HELD
Largest discrepancy: modelled 29 m length is far short of the documented 150 ft (45.7 m) hotel, so the block reads truncated despite correct facade rhythm
footprintProblem: too-small

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).

Evidence: nomination Text Section 7/form and Photos from cache-az2-1 compared with a render of candidate.gltf (pipeline/render_gltf_png.py) and the sculpt.py opening/feature specification for elevations not facing the render camera.

Critique: Two-storey flat-roof block with five arched upper bays, three balconies, display windows and offset doors matches the nomination photo well; cornice band present. Wall colour is paler/tanner than the darker cast-concrete/brick-toned photo, and side/rear window regularity is inferred. Identity is point-in-footprint (score 90) but footprint 350 m2 cannot contain the documented 150x40 ft plan.

Regression/detail check: Balconies are railings, not solid slabs; no signage lettering invented; arched windows stay regular and not over-complicated.

## Re-judge (stage-5, independent)

Final scores: 4/4/4/3/2 = 3.40
Verdict: HELD
Largest discrepancy: documented 45.7 m length now modelled but extends beyond the 29 m partial footprint, so footprint fit remains unverifiable from the matched polygon
footprintProblem: too-small

Score order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Independent re-judge (did not sculpt/fix): prior JUDGE.md + README, nomination photo/evidence from cache, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf render; far-side features checked against README stage-5 specification.

Critique: Stage-5 reorientation fixes the truncated block: 12.2 m front with five arched bays/three balconies (far side in render), long side rhythm, flat roof/cornice and darker cast-concrete tone. Identity is point-in-footprint but the footprint cannot contain the documented 150x40 ft plan.

Regression/detail check: Vs stage-3: same facade elements extended to documented length, no new ornament; balconies remain railings, no signage lettering, arched windows regular.
