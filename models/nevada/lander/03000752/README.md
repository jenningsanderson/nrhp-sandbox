---
nrhp_ref: 786922
name: Gridley Store
state: nevada
county: lander
city: Austin
address: 247 Water St.
gers_id: 692cb8d3-768d-4954-a06f-e37fa8c21dd0
overture_version: 1
status: finished
held_reason: null
lon: -117.062954625
lat: 39.489570924999995
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000752.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000752.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000752
sculpt: sculpt.py
anchor:
  lon: -117.062954625
  lat: 39.489570924999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001ab3db1d08445dc0ef2b20feabbe4340f67d384808445dc0cd8fbfb4a8be4340e55d9ac706445dc0d3669c86a8be4340d3f2a89d06445dc08ac2d3d0abbe43401ab3db1d08445dc0ef2b20feabbe4340
  bbox:
  - -117.0630055
  - 39.489518
  - -117.0629038
  - 39.4896238
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 4767858e-1d29-46ac-894c-7559a05957ea
  judge_agent: 78460470-c794-41bb-bf2b-54c6df061e65
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000752 — Gridley Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1863 one-story granite store, south-facing, wood-shingled front-gable roof, simple rectangle, two large front entries (left wider) double-leaf French doors 10+10 lights 5-light transoms, large quoins rear, stone band across front gable at eaves, two square wood bell-support posts above front ridge, rear entry + brick-framed 6-light window, brick flue rear gable, circular tie-rod plate + signs front. Photos 1-3 viewed.

## Match decision

Chosen GERS `692cb8d3-768d-4954-a06f-e37fa8c21dd0` v1, score 38.2, dist 1.8 m,
area 88.3 m², sources OpenStreetMap. score 38.2 dist1.8m margin7.9; 7.9x11.1m fits one-story store; rejected 205.6m2 neighbour NW as oversize/other building.
Anchor = footprint ring vertex-mean (-117.062954625, 39.489570924999995), never the NRHP point
(-117.06302018899999, 39.48958747300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.9×11.1 m block on footprint axes
   (u at 175.7°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 3.6 m / total 6.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 03000752 Gridley Store

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photo sheet in the
nevada-2026-12-30 tranche1-2 cache, and tranche1-2.json match data.
Note: the PNG renderer ignores wall texture color, so materials were scored
from the sculpt.py WALL/ROOF/TEXTURE palette, not the tan render walls.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Quoins, French-door light divisions/transoms and tie-rod/sign lettering are simplified; rear elevation is minimal.
footprintProblem: none

## Assessment
One-story granite rectangle, wood-shingled front gable, two unequal front entries (left wider), sign board, disc tie-rod plate, twin bell-support posts and rear flue match Photos 1-2.

## Regression / detail checks
Window/door regularity: two regular front door bays, no irregular overlaps. Silhouette: bell posts present and correctly paired; no invented chimney/dormer beyond rear flue.

## Fix instructions
Optional: add corner quoins, door muntin/transom divisions and stone band detail.
