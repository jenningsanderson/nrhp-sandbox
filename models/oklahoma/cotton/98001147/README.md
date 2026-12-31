---
nrhp_ref: '98001147'
name: Walters Rock Island Depot
state: oklahoma
county: cotton
city: Walters
address: 220 W. Nevada
gers_id: 400c0cc4-276d-4659-9c76-58967b80a9ff
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -98.31171725
lat: 34.35453775
eave_height_m: 3.7
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001147.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001147.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001147
sculpt: sculpt.py
anchor:
  lon: -98.31171725
  lat: 34.35453775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001e166a4df39358c06bb8c83d5d2d4140433a3c84f19358c0a6b6d4415e2d414084f57f0ef39358c037fc6eba652d414077137cd3f49358c0cc79c6be642d41401e166a4df39358c06bb8c83d5d2d4140
  bbox:
  - -98.311818
  - 34.354408
  - -98.311616
  - 34.354667
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 98001147 — Walters Rock Island Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): roof overhangs/ridges reduced so centered bay, eaves and enlarged decorative brackets read; bay proud both sides with triple track-side windows, legible Walters name plate; addressing judge largest discrepancy (overshot roof planes swallowing bay/eaves/brackets).
Status held: awaiting independent judge; stage-5 fix candidate awaiting re-judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1920 one-story Italianate depot, red ceramic-tile hipped roof, extended open eaves with decorative wood brackets, concrete foundation, red brick lower walls / stucco upper with brick trim and quoins, centered gabled cross-section forming bay windows both sides with 'Walters' name plate, brick chimney toward south end; west (track) fenestration sequenced in text: 12/1, pedestrian door, 12/1, bay (6/1+triple 9/1+6/1), 12/1, pedestrian door, freight door; east rear freight door, paired and bay windows; north two windows + hanging sign, south three small 6-pane. Photos 1-2 viewed.

## Match decision

Chosen GERS `400c0cc4-276d-4659-9c76-58967b80a9ff` v4, score 39.3, dist 0.7 m,
area 280.8 m², sources Microsoft ML Buildings. score 39.3, dist 0.7m, margin 39.3; 26.7x10.6m rectangle on NNW-SSE axis fits long depot plan.
Anchor = footprint ring vertex-mean (-98.31171725, 34.35453775), never the NRHP point
(-98.31169648399998, 34.35465262100007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -71.2°),
   roof/tower/dome massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, columns/porch/marquee/signage/chimneys as
   documented; lettering not modelled.

Heights eave 3.7 m / total 6.4 m from nomination storeys and
photo proportion (see sculpt.py SPEC note). Palette wall [0.78, 0.7, 0.58],
roof [0.58, 0.26, 0.2], accent [0.45, 0.24, 0.19], texture stucco.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 98001147 Walters Rock Island Depot

Scores: 3/2/3/4/4 = 3.20
Verdict: HELD
Largest discrepancy: overshot intersecting red roof planes swallow the centered bay, extended eaves and decorative brackets, obscuring the documented track-side fenestration sequence
footprintProblem: none

Independent judge (separate from sculptor), cache-ok1-0. Compared candidate.gltf render
(render-judge-98001147.png in cache) against cached NPS nomination Section 7 text and
Photos sheet. Score order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Materials scored
from documented palette/texture in sculpt.py/README where the render washes wall
texture to tan.

Long 26.7x10.6 m footprint, one-story massing, red tile roof, stucco/brick palette and chimney are convincing. Openings do not yet show the sequenced 12/1 windows, pedestrian/freight doors and triple bay windows, and the cross-gable/bay roofs overhang as sharp slabs. Regression/detail: restore regular sash rectangles and bay rhythm, keep the chimney, and make the Walters name plate/sign a simple legible plate rather than roof geometry.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: overshot intersecting red roof planes still swallow centered bay, extended eaves and brackets, obscuring track-side fenestration sequence
footprintProblem: none
Re-judge (separate): stage-5 render vs cached NPS photo/Section 7 (cache-ok1-0). Long massing, red tile, stucco/brick and chimney convincing; sequenced openings improved but bay rhythm still roof-obscured. Regression vs stage-3: sash rectangles regular, chimney kept, no invented signage geometry.
