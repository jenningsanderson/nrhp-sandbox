---
nrhp_ref: '75001163'
name: Ailman, H. B., House
state: new-mexico
county: grant
city: Silver City
address: 314 W. Broadway
gers_id: 4a67c7ff-ed80-45f6-bb9c-983c0ee0540e
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -108.27845279
lat: 32.77035449
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001163.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001163.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001163
sculpt: sculpt.py
anchor:
  lon: -108.27845279
  lat: 32.77035449
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000002905dd5ed2115bc086f425659c624040d888bbd5ce115bc0aa8889bc9b624040374cd98ece115bc0d87047ee9f6240406bb2eb83d1115bc0842a357ba06240408fe78e59d1115bc047aaeffca262404029a61cddd2115bc047061445a3624040dbf1cb05d3115bc00d3c52d8a06240405efef96cd3115bc06c729deba0624040e7e104a6d3115bc01b248e869d624040b1e2af24d4115bc062180b9e9d6240404671d8c7d4115bc061ad35ef9362404011d77b3bd3115bc037d263a59362404011058e5fd3115bc0fd63c6809162404006329644d1115bc0ce55f31c916240408f5d58edd0115bc07e022846966240409b4d918dd1115bc06cf35a6496624040a7406667d1115bc0a68f0aad98624040dc679599d2115bc02f7315e6986240402905dd5ed2115bc086f425659c624040
  bbox:
  - -108.2786121
  - 32.7700535
  - -108.2782323
  - 32.7706076
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 3e10ccee-84ea-462e-986a-42dae35389a1
  judge_agent: 43767178-df9f-46dc-a645-718aabb5d57d
  fix_agent: de5f8c54-b681-4870-940f-44446a57b842
  rejudge_agent: caa30722-e00b-4d2f-969c-18a4a5f50339
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 75001163 — Ailman, H. B., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1881 two-story locally-fired brick, 2.5-story square turret inset SW, Mansard metal roofs, decorated shingles upper story/turret, gable dormers all turret sides + main east/west/south, large bay windows south/east lower, wooden urns, bracketed entablatures, 1890s flat-roof single-story west addition, metal veranda on eight squared posts sheltering front door. Photos viewed.
Nomination availability: Text PDF fetched/read; Photos PDF fetched/viewed (cache-nm9).

## Match decision

Chosen GERS `4a67c7ff-ed80-45f6-bb9c-983c0ee0540e` v2, score 90.0, dist 0.0 m,
area 1031.4 m², sources OpenStreetMap, Microsoft ML Buildings, Overture name None.
Point-in-footprint, but footprint is merged/oversize (1031m2, incl. later garage/grounds structures); model at house scale centred on anchor, flagged.
Anchor = footprint ring vertex-mean (-108.27845279, 32.77035449), never the NRHP point
(-108.27840265399999, 32.77007873800005).
Footprint problem: merged oversize footprint 1031m2 vs house; anchor may be off-centre.

## Model / stages / palette / heights

1. Massing: footprint-rooted 28×14 m main block on footprint axes
   (u at 180°, front at +v), roof hip, plus documented wings where present.
2. Openings/features: 6 front bays, 3 side bays, 2 floor(s), rect openings, entry per evidence.
3. Refinement: documented porch/balcony/parapet/dormer/chimney/band features in sculpt.py; lettering not modelled.

Heights eave 6.4 m / total 9.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference flagged above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

None yet — awaiting independent judge. No scores claimed.

## Stage 5 (fix round, awaiting re-judge)

Rebuilt massing compact: dominant 2.5-storey SW turret with Mansard + cupola, two-tier steep Mansard on main brick block, distinct low flat-roof west addition, south/east bay windows, larger dormers, bracketed entablatures, veranda urns, deeper brick colour.
Candidate = stage-5 (`rounds/stage-5.gltf`); FOOTPRINTS/anchor unchanged. No new scores claimed.

## Stage 6 (second fix round, awaiting re-judge)

Main block shortened, west addition demoted, veranda confined to house front on squared posts with bases/entablature, decorated-shingle courses added upper storey and turret, windows darkened from pale slabs.
Material fix: wall colour now carried as explicit glTF `baseColorFactor` in the evidence colour over a light texture pattern (was texture-only, rendered pale).
Candidate = stage-6 (`rounds/stage-6.gltf`); FOOTPRINTS/anchor/GERS unchanged. No new scores claimed.
