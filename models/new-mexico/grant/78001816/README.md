---
nrhp_ref: '78001816'
name: L. C. Ranch Headquarters
state: new-mexico
county: grant
city: Gila
address: Off U.S. 260
gers_id: 428d5312-aafb-4528-9023-7ba4ea4e71d5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.58132874
lat: 32.96438943
eave_height_m: 3.6
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001816.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001816.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001816
sculpt: sculpt.py
anchor:
  lon: -108.58132874
  lat: 32.96438943
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000099744ac34255bc01385f12e727b40406c0b2a0538255bc0f5adc55d737b4040c5c6bc8e38255bc0688fbc186f7b404046bb65e231255bc0637c98bd6c7b40404c361e6c31255bc08ba71e69707b4040e67ee25b33255bc00e107118717b40401bf1643733255bc0a23fd939727b40409e3f129b34255bc042c1d6b6727b4040099744ac34255bc01385f12e727b4040
  bbox:
  - -108.581577
  - 32.964256
  - -108.5811415
  - 32.9644582
publishable: false
footprint_problem: wrong-identity
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 3e10ccee-84ea-462e-986a-42dae35389a1
  judge_agent: 43767178-df9f-46dc-a645-718aabb5d57d
  fix_agent: de5f8c54-b681-4870-940f-44446a57b842
  rejudge_agent: caa30722-e00b-4d2f-969c-18a4a5f50339
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001816 — L. C. Ranch Headquarters

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Adobe ranch headquarters: original U-shaped flat-roof adobe house with vigas/zaguan, post-1890 fifteen-room Victorian L addition making E plan, entire house pitched roof, portal along 187ft front (south), larger windows/higher ceilings in addition, store/post office across road not modelled. Photos 1-2 viewed (store + house front through trees).
Nomination availability: Text PDF fetched/read; Photos PDF fetched/viewed (cache-nm9).

## Match decision

Chosen GERS `428d5312-aafb-4528-9023-7ba4ea4e71d5` v4, score 24.1, dist 15.9 m,
area 557.6 m², sources Microsoft ML Buildings, Overture name None.
Nearest footprint 15.9m, score 24.1, assumptive: large 558m2 footprint fits E-plan house scale; second candidate 191m2 at 16.8m could be an outbuilding - identity provisional.
Anchor = footprint ring vertex-mean (-108.58132874, 32.96438943), never the NRHP point
(-108.58103252899997, 32.96448318400007).
Footprint problem: complex E-plan approximated; footprint may merge wings; assumptive match.

## Model / stages / palette / heights

1. Massing: footprint-rooted 42×15 m main block on footprint axes
   (u at 168°, front at +v), roof gable_u, plus documented wings where present.
2. Openings/features: 9 front bays, 2 side bays, 1 floor(s), rect openings, entry per evidence.
3. Refinement: documented porch/balcony/parapet/dormer/chimney/band features in sculpt.py; lettering not modelled.

Heights eave 3.6 m / total 5.6 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 (fix round, awaiting re-judge)

Pitched roofs added over all three E-plan rear prongs (were roofless); front openings enlarged and differentiated (smaller original-adobe west, larger Victorian east); central zaguan arch enlarged; viga ends over portal.
Candidate = stage-5 (`rounds/stage-5.gltf`); FOOTPRINTS/anchor unchanged. No new scores claimed.

## Stage 6 (second fix round, awaiting re-judge)

Front widened toward 187 ft portal with depth trimmed, main roof lowered, front openings enlarged with doors, sloped portal on heavier columns, zaguan rebuilt with piers/head/recessed passage/full-height arch. Identity caveat unchanged.
Material fix: wall colour now carried as explicit glTF `baseColorFactor` in the evidence colour over a light texture pattern (was texture-only, rendered pale).
Candidate = stage-6 (`rounds/stage-6.gltf`); FOOTPRINTS/anchor/GERS unchanged. No new scores claimed.
