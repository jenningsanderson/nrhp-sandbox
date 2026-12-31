---
nrhp_ref: '88001555'
name: Heating Plant
state: new-mexico
county: grant
city: Silver City
address: 10th St. NE of Bowden Hall, WNMU
gers_id: 2b66fde7-94a5-4e7a-a327-36b5b722344a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.28177926
lat: 32.77570336
eave_height_m: 5.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001555.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001555.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001555
sculpt: sculpt.py
anchor:
  lon: -108.28177926
  lat: 32.77570336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000831e1e107125bc0516c054d4b634040548039c409125bc0f796cd774b63404007b5dfda09125bc0e1bc93aa48634040ba6587f807125bc0cf51a280486340400831e1e107125bc0516c054d4b634040
  bbox:
  - -108.2818515
  - 32.7756501
  - -108.2817311
  - 32.7757406
publishable: false
footprint_problem: wrong-identity
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 3e10ccee-84ea-462e-986a-42dae35389a1
  judge_agent: 43767178-df9f-46dc-a645-718aabb5d57d
  fix_agent: de5f8c54-b681-4870-940f-44446a57b842
  rejudge_agent: caa30722-e00b-4d2f-969c-18a4a5f50339
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001555 — Heating Plant

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1909 painted brick California Mission Revival heating plant/manual arts, two-story + basement square plan 30x50ft boundary, hipped metal round Spanish tile roof, four hipped dormers wood-shingle louvered fronts, 4/4 tandem double-hung arched transoms concrete sills segmental arches, single four-panel door. Photo north facade viewed: arched openings, two front dormers.
Nomination availability: Text PDF fetched/read; Photos PDF fetched/viewed (cache-nm9).

## Match decision

Chosen GERS `2b66fde7-94a5-4e7a-a327-36b5b722344a` v4, score 28.0, dist 12.0 m,
area 100.6 m², sources Microsoft ML Buildings, Overture name None.
Top candidate is named Hunter Hall (wrong building) rejected; chosen unnamed 101m2 footprint 12m away fits square heating plant scale - provisional reassignment.
Anchor = footprint ring vertex-mean (-108.28177926, 32.77570336), never the NRHP point
(-108.28196548599999, 32.77574641700005).
Footprint problem: reassigned from Hunter Hall; identity provisional.

## Model / stages / palette / heights

1. Massing: footprint-rooted 11×10 m main block on footprint axes
   (u at 0°, front at +v), roof hip, plus documented wings where present.
2. Openings/features: 3 front bays, 3 side bays, 2 floor(s), arch openings, entry per evidence.
3. Refinement: documented porch/balcony/parapet/dormer/chimney/band features in sculpt.py; lettering not modelled.

Heights eave 5.6 m / total 8.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 (fix round, awaiting re-judge)

Two stacked window rows replaced by one row of tall arched tandem windows/door; wall/eave lowered with broad eave slab; dormers enlarged (front pair prominent).
Candidate = stage-5 (`rounds/stage-5.gltf`); FOOTPRINTS/anchor unchanged. No new scores claimed.

## Stage 6 (second fix round, awaiting re-judge)

Roof lowered, plan widened toward 30x50 ft, front corrected to three arched windows + offset door, dormers rebuilt small/hipped/louvered and sunk into roof.
Material fix: wall colour now carried as explicit glTF `baseColorFactor` in the evidence colour over a light texture pattern (was texture-only, rendered pale).
Candidate = stage-6 (`rounds/stage-6.gltf`); FOOTPRINTS/anchor/GERS unchanged. No new scores claimed.
