---
nrhp_ref: 70000166
name: Bloom, Frank G., House
state: colorado
county: las-animas
city: Trinidad
address: 300 block of Main St.
gers_id: daef43a9-bf26-4fdd-a182-cedb8e995d60
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -104.50237545
lat: 37.16945948571429
eave_height_m: 9.4
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000166.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000166.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000166
sculpt: sculpt.py
anchor:
  lon: -104.50237545
  lat: 37.16945948571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000F000000AA2FA6F427205AC040E48810B29542401B16FE6728205AC00AD1C6B6B1954240CED7762428205AC023FF27DAB095424068E1575128205AC0B790ECB6B095424015CF8F7527205AC0367689EAAD954240C9C1B68F26205AC00CDD369DAE9542404611AD7026205AC0480F8D38AE95424046E6368625205AC0717495EEAE9542400553CDAC25205AC03B75406DAF954240A60815C124205AC0F9991F24B095424016D5C7E825205AC0517754EBB3954240D427B9C326205AC04B8C0A41B3954240BCFCF3D926205AC07567DC8AB3954240FD5B131C28205AC03464E190B2954240AA2FA6F427205AC040E48810B2954240
  bbox:
  - -104.5024662
  - 37.16937
  - -104.5022433
  - 37.1695532
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000166 — Bloom, Frank G., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Nomination + Photo 1 viewed: 1882 French/rococo Victorian brick+native stone three-story 15 rooms, metal-clad Mansard roof central tower/cupola dormers, wood porch/veranda three sides, ornate trim.

## Match decision

score51 dist3m name Bloom Mansion margin22; 249m2.
Chosen GERS `daef43a9-bf26-4fdd-a182-cedb8e995d60` v2, score 51.1, dist 3.0 m,
area 249 m², margin 22.0, sources OpenStreetMap, Microsoft ML Buildings, Overture height 4.772896766662598, name 'Bloom Mansion', evidence ['dist 3.0m', "name-sim 0.56 'Bloom Mansion'"].
Anchor = footprint ring vertex-mean (-104.50237545, 37.16945948571429), never the NRHP point [-104.50249344699995, 37.16946184400007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.2×16.5 m block (u at -63.9°, front +v), hip roof, 3 stories.
2. Openings/features: 4 front/back bays, 4 side bays, door at t=0.5 per Section 7/photos.
3. Refinement: foundation band plus documented features in sculpt.py stage 3.

Heights eave 9.4 m / total 12.6 m — Overture 4.77m far below 3-story; form/photo.
Gaps/inference: Mansard approximated hip+dormers/tower. Mapillary not used.

## Judge reviews

# Independent judge — 70000166 Bloom, Frank G., House (las-animas County, Colorado)

Evidence: README Section 7 summary + NPS Photos PDF pp.1-2 from cache-nps (text+photos); candidate.gltf rendered with pipeline/render_gltf_png.py and compared to photo/text. Regression/detail pass: window regularity/bay rhythm and silhouette tokens (spire/dome/cupola/tower vs statue/finial, chimneys/dormers) checked; no statue/spire confusion found unless noted in largest discrepancy. Renderer ignores wall texture (tan walls), so materials/color scored from README palette.

Scores: 3/3/2.5/3.5/4 = 3.20
(massing/roof, openings/bays, features, materials/color, footprint fit)
Verdict: HELD
Largest discrepancy: Mansard roof approximated as hip, central tower/cupola token; three-side veranda reduced to side strip, ornate trim absent
footprintProblem: none
