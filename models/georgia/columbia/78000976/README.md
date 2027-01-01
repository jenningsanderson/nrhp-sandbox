---
nrhp_ref: '78000976'
name: Kiokee Baptist Church
state: georgia
county: columbia
city: Appling
address: Kiokee Rd.
gers_id: ddf17f8f-109d-4e90-8042-bdfb170d7715
overture_version: 4
status: finished
held_reason: null
lon: -82.29203785
lat: 33.5781307
eave_height_m: 5.4
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000976.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000976.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000976
sculpt: sculpt.py
anchor:
  lon: -82.29203785
  lat: 33.5781307
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ce119e75b29254c078ac63a6fec940402f26474baf9254c0c0ba8509fec940400c676d09af9254c0cfa33db901ca4040ab52c433b29254c088951b5602ca4040ce119e75b29254c078ac63a6fec94040
  bbox:
  - -82.2921423
  - 33.5780651
  - -82.2919334
  - 33.5781963
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: ee1e1ab6-433a-4b17-be90-514a73be551a
  judge_agent: bc2448d5-6475-4305-80ff-5a687b6cd1ac
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000976 — Kiokee Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was judge gate, no geometry).
Status held: stage-3 judged (see JUDGE.md); stage-5 fix awaiting separate re-judge.

## Evidence

1808 one-story brick, Flemish bond handmade brick, stone lintels (concrete-covered), gable roof eaves flare slightly, boxed wood cornice, 12/12 windows wood shutters, three entrances six-panel doors, cedar shingle roof, concrete border lower four feet, stone steps/sills, round slatted window each gable; spec 60x40ft, 15ft clear, three large doors, windows four front/four back/two each end, two large round gable windows, small window above pulpit (not modelled separately). Photos viewed south+east and east facades.

## Match decision

Chosen GERS `ddf17f8f-109d-4e90-8042-bdfb170d7715` v4, score 90.0, dist 0.0 m,
area 225.8 m², sources Microsoft ML Buildings. score 90.0 point-in-footprint, margin 90.0; 18.2x12.6m / 225.8m2 vs documented 60x40ft=223m2 exact convergence.
Anchor = footprint ring vertex-mean (-82.29203785, 33.5781307), never the NRHP point (-82.29209503899995, 33.57811548300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes, roof/tower/porch massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, quoins/pilasters, chimneys, porch/balcony/steps, clock/oculus/disc details as documented; lettering not modelled.
5. Fix (stage-5, f-ga3): steps moved from blank east gable end to west/rear entrance door; small pulpit window added high on east end; shutters darkened/narrowed so they read as wood shutters not trim slabs. PASS stage-3 massing/window regularity otherwise unchanged (regression check).

Heights eave 5.4 m / total 8.8 m. Eave 5.4m/total 8.8m from 15ft-clear spec + photo proportion; Overture height 3.68m noted.
Gaps/inference are flagged in held_reason and evidence above; unseen elevations follow the documented rhythm.
Mapillary: searched only where NPS photos were not digitized (see evidence); no usable pano coverage found there, otherwise not needed.

## Judge reviews

# Judge review — 78000976 Kiokee Baptist Church

Independent judge (separate from sculptor, j-ga3, cache-ga3), stage-3 candidate render vs nomination Section 7/photos in cache. LOCAL ONLY.
Scores: 4/4/4/3/4 = 3.8
Verdict: PASS
Largest discrepancy: steps lead to a blank gable-end wall (no door on that end) and the small pulpit window is omitted; shutters read as trim slabs
footprintProblem: none

Section 7 + photos (south/east, east) viewed. One-story brick 60x40ft mass matches footprint area almost exactly, steep gable cedar roof, boxed cornice, concrete lower border, round slatted gable windows, tall regular windows and three-entrance logic are all present. Minor: one end has steps without a door, eave flare and Flemish-bond/handmade texture are only palette-deep, pulpit window omitted as README admits. Regression/detail: window regularity excellent, round gable windows correct silhouette detail, no chimneys/dormers/signage documented.
Pass bar: mean>=3.5, none<3, footprint>=3 (massing/roof, openings/bays, features, materials/color, footprint fit).

## Independent re-judge rj-ga8b-ga1 (stage-5)

Re-judge separate from sculptor/fixer. Section 7 + tranche-cache photos read
(text-only where Photos not digitized, as noted); candidate.gltf verified
byte-identical to rounds/stage-5.gltf and rendered with
pipeline/render_gltf_png.py, compared against evidence and stage-3 render.
Categories: massing/roof, openings/bays, features, materials/color,
footprint fit (pass mean>=3.5, none<3, footprint>=3).

Final scores: 4/4/4/3/4 = 3.8
Verdict: PASS
Largest discrepancy: brick rendered pale tan rather than handmade Flemish-bond red brick, and gable round-window slats/shutter detail remain simplified
footprintProblem: none

Stage-5 verified: steps moved from blank east gable end to west/rear entrance, small pulpit window added high on east end, shutters darkened/narrowed to read as wood shutters. One-story gable-roofed brick church, boxed cornice, 12/12 rhythm four front/four back/two each end, round gable windows, concrete lower border and stone steps match Section 7/photos; footprint 18.2x12.6 m / 225.8 m2 converges on documented 60x40 ft (score 90.0). Regression vs stage-3: PASS massing/window regularity unchanged, no unevidenced complexity, no chimney/spire/signage invented (none documented).
