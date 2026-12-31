---
nrhp_ref: '88000496'
name: Huechling, Otto, House
state: new-mexico
county: grant
city: Mimbres
address: E of NM 61
gers_id: d738b6ba-8ac6-4e49-8302-2d0451daa185
overture_version: 4
status: finished
held_reason: null
lon: -107.96803816
lat: 32.84290842
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000496.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000496.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000496
sculpt: sculpt.py
anchor:
  lon: -107.96803816
  lat: 32.84290842
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001ee85729f3fd5ac08027d2a2e36b40402f4d11e0f4fd5ac030da3e3fe76b4040a030cd19f6fd5ac0552c239ae56b40408fcb1363f4fd5ac039398dfee16b40401ee85729f3fd5ac08027d2a2e36b4040
  bbox:
  - -107.9681458
  - 32.8428343
  - -107.9679664
  - 32.8429946
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 3e10ccee-84ea-462e-986a-42dae35389a1
  judge_agent: 43767178-df9f-46dc-a645-718aabb5d57d
  fix_agent: de5f8c54-b681-4870-940f-44446a57b842
  rejudge_agent: caa30722-e00b-4d2f-969c-18a4a5f50339
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88000496 — Huechling, Otto, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1917 stuccoed adobe center-hall house, asphalt shingle hipped roof with gablets, 2/2 double-hung + later sliders, single doors, porch with chamfered posts on three sides, SW facade centered door flanked symmetrically, SE facade two window/door/window groupings. Photo 38 viewed.
Nomination availability: Text PDF fetched/read; Photos PDF fetched/viewed (cache-nm9).

## Match decision

Chosen GERS `d738b6ba-8ac6-4e49-8302-2d0451daa185` v4, score 23.1, dist 16.9 m,
area 137.7 m², sources Microsoft ML Buildings, Overture name None.
Nearest 16.9m score 23.1 assumptive; 138m2 footprint fits house+porch scale; 25m2 neighbour rejected as outbuilding fragment.
Anchor = footprint ring vertex-mean (-107.96803816, 32.84290842), never the NRHP point
(-107.96798465799998, 32.84267519100007).
Footprint problem: assumptive match; porch footprint inclusion uncertain.

## Model / stages / palette / heights

1. Massing: footprint-rooted 14×10 m main block on footprint axes
   (u at 135°, front at +v), roof hip, plus documented wings where present.
2. Openings/features: 4 front bays, 3 side bays, 1 floor(s), rect openings, entry per evidence.
3. Refinement: documented porch/balcony/parapet/dormer/chimney/band features in sculpt.py; lettering not modelled.

Heights eave 3.4 m / total 5.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.
