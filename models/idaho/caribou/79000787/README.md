---
nrhp_ref: '79000787'
name: Hopkins, William, House
state: idaho
county: caribou
city: Soda Springs
address: E. Hooper Ave.
gers_id: 4c149219-77cf-4d44-a23f-14cb729e23ba
overture_version: 1
status: finished
held_reason: null
lon: -111.593155475
lat: 42.659247
eave_height_m: 3.1
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000787.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000787.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000787
sculpt: sculpt.py
anchor:
  lon: -111.593155475
  lat: 42.659247
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000029bb4f44f5e55bc0c1470e2263544540f39eb93df7e55bc0d384ed27635445407c3da940f7e55bc0b0b4424761544540e8f9d346f5e55bc09f7763416154454029bb4f44f5e55bc0c1470e2263544540
  bbox:
  - -111.5932161
  - 42.659218
  - -111.5930949
  - 42.659276
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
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

# 79000787 — Hopkins, William, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1896 modest one-story black basalt house, limestone quoins/window frames, brick segmental arches over windows, carved brackets on front-porch posts, frame shed rear addition (kitchen/dining), later cinder-block bathroom right rear, two stone rooms. Photo viewed front from south: gable end with tall arched window, south porch, brick chimney.

## Match decision

Chosen 4c149219 v1 name-sim 'William Hopkins House' area62.5m2 9.9x6.4m at NRHP point, exact-name identity (distM field 118.6 inconsistent with centroid at point). Rejected unnamed distant blocks.
Anchor = footprint ring vertex-mean (-111.593155475, 42.659247), never the NRHP point
(-111.59314343599999, 42.659154872000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.9x6.4 m block on footprint axes
   (u at 0°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.1 m / total 5.4 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.2, 0.19, 0.18, 1], roof [0.42, 0.36, 0.3, 1], accent [0.82, 0.78, 0.68, 1], texture stone.
Gaps: Rear shed/bathroom extents from text only; porch width from photo. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 79000787

Independent critical judge (did not sculpt this model). Compared candidate render
(pipeline/render_gltf_png.py) and sculpt.py geometry/materials against nomination
Section 7 text and Photos PDF sheet in the tranche1-0 evidence cache, and the
match record in idaho-matches.json. Note: the renderer's painter ordering and
default wall colour obscure some openings; materials scored from sculpt.py
WALL/ROOF/ACCENT/TEXTURE constants, openings from geometry calls.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Front/gable-end orientation and porch extent are only partly resolved against the single south photo; rear shed/bathroom extents are text-only.
footprintProblem: none

Exact-name 9.9x6.4m footprint, one-story black basalt walls, limestone quoins, arched windows, bracketed porch, rear shed addition and brick chimney match nomination/photo; opening placement on the long facade is the weakest element.
