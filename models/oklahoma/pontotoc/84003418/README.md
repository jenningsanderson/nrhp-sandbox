---
nrhp_ref: '84003418'
name: Pontotoc County Courthouse
state: oklahoma
county: pontotoc
city: Ada
address: 12th and Broadway
gers_id: fb2781f7-6291-46eb-96ae-023b93e72756
overture_version: 2
status: finished
held_reason: null
lon: -96.67946253
lat: 34.77263093
eave_height_m: 13.5
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003418.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003418.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003418
sculpt: sculpt.py
anchor:
  lon: -96.67946253
  lat: 34.77263093
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000063dbfd85792b58c0be8eeed6e86241404ecef5227f2b58c05f58a3c3e862414048b2fd1a7f2b58c0e091674de2624140925f9a7d792b58c0aa08dc5fe262414063dbfd85792b58c0be8eeed6e8624140
  bbox:
  - -96.6796348
  - 34.7725312
  - -96.6792902
  - 34.7727307
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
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

# 84003418 — Pontotoc County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed, cache-ok3-0)

Four-story faced-stone-block courthouse, projecting cornice + balustraded parapet concealing attic fourth story, rusticated ground floor with false relieving arches over windows, Corinthian pilasters separating second/third floor bays, flat roof. Photo 1 viewed (front facing NW).

## Match decision

Chosen fb2781f7 score62.7 dist2.3m area683.2m2 name-sim 1.00 'Pontotoc County Courthouse', margin 39.6; 31.6x22.0m rectangle.
Chosen GERS `fb2781f7-6291-46eb-96ae-023b93e72756` v2, score 62.7, dist 2.3 m,
area 683.2 m², Overture height 6.774007797241211, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-96.67946253, 34.77263093), never the NRHP point
(-96.67944833099995, 34.77275024800008).

## Model / stages / palette / heights

1. Massing: footprint-rooted frame u -15.8..15.8 m at 0°, v -11.0..11.0 m; roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage forms as documented; lettering not modelled.

Heights eave 13.5 m / total 15.0 m from nomination stories and photo
proportion. Gaps/inference are flagged in held_reason and match decision above;
unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge — 84003418 Pontotoc County Courthouse
Independent judge (separate from sculptor, wave3 A). Evidence: cache-ok3-0 nomination Section 7 + photos (text-only where labelled); candidate.gltf rendered with pipeline/render_gltf_png.py, painter-sort occlusion and tan wall rendering discounted where README palette/coding checked. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: attic fourth story behind balustraded parapet and Corinthian pilasters are thin; rusticated ground-floor relieving arches read as triangular infill in render.
footprintProblem: none
Critique: Named footprint (62.7, 2.3 m, 31.6x22.0 m), projecting cornice/parapet, regular upper bays and stone palette fit photo; ground floor differentiation present but crude.
Regression/detail check: Bay rhythm regular; balustrade present, no spurious dormers/spire/signage.
