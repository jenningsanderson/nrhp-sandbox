---
nrhp_ref: '02000175'
name: First Presbyterian Church
state: oklahoma
county: jefferson
city: Waurika
address: 124 West Broadway
gers_id: cb25c05e-7067-47d9-9a0f-f44b12b39e88
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; below judge pass bar (mean 2.6, verdict HELD); ships with quality
  noted, iteration continues; identity_held: merged/oversize footprint, text-only
  (photos not digitized); awaiting judge'
lon: -98.00256533
lat: 34.16530655
eave_height_m: 6.2
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000175.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000175.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000175
sculpt: sculpt.py
anchor:
  lon: -98.00256533
  lat: 34.16530655
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ea9cfa9b2b8058c02c7bb71e2a1541404344204d2b8058c097bbe01d2a154140f661bd512b8058c0cbed03352115414039019711288058c0e32fd2302115414086e3f90c288058c0affdae192a1541404a97fe25298058c0d97c5c1b2a15414021185124298058c06cbaf9a12d154140c01d4d9a2b8058c0bfb854a52d154140ea9cfa9b2b8058c02c7bb71e2a154140
  bbox:
  - -98.0026617
  - 34.1650754
  - -98.0024445
  - 34.1654555
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality
    noted, iteration continues; below judge pass bar (mean 2.6, verdict HELD); ships
    with quality noted, iteration continues; identity_held: merged/oversize footprint,
    text-only (photos not digitized); awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000175 — First Presbyterian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: identity_held: merged/oversize footprint, text-only (photos not digitized); awaiting judge. No judge scores claimed.

## Evidence

1908 brick one-story side-tower church, Prairie School touches: wide overhanging boxed eaves, front-gabled asphalt roof, green wood shingles in gable ends and on tower, historic metal tower roof, triple facade window (21/1 flanking 35/1) with transom, narrow double wood doors front and west, 56/4 side windows, brick buttresses, white brick belt course, rear brick apse. Photos PDF not digitized - text-only evidence.

## Match decision

Chosen nearest candidate 0 score 25.7 dist 14.3m area 713.9m2; footprint larger than church (merged/north strip), modelled church block+tower within south portion, identity_held. Candidate 1 thin 46x7m strip rejected. Chosen GERS `cb25c05e-7067-47d9-9a0f-f44b12b39e88` v4, score 25.7, dist 14.3 m, area 713.9 m², sources Microsoft ML Buildings. Anchor = footprint ring vertex-mean (-98.00256533, 34.16530655), never the NRHP point (-98.00229692799996, 34.165037994000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (angle 0°), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos as coded explicitly in `sculpt.py`.
3. Refinement: bands/cornices, chimneys, porch/steps, parapets/signage slabs as documented; lettering not modelled.

5. Fix (judge 3/3/2/3/2 HELD, merged): tower capped at total 10.0m with green-shingled upper stage/pyramid, green gable-end shingles, wide boxed eaves, unified triple-window surround frame, rounded apse with cone roof replacing hipped box. Merged footprint/identity_held unchanged.

Heights eave 6.2 m / total 10.0 m from story count and photo proportion. Palette wall [0.58, 0.36, 0.3, 1], roof [0.32, 0.3, 0.3, 1], accent [0.3, 0.42, 0.34, 1], texture brick. Gaps/inference flagged in held_reason and evidence above; unseen elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 02000175

Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: merged 713.9m2 footprint with church block placed in south portion; tower rises to 13.2m vs README total 10.0m and green-shingled gable/tower treatment absent
footprintProblem: merged

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each). Pass bar mean>=3.5, none<3, footprint>=3. Separate judge, not sculptor; candidate.gltf rendered with pipeline/render_gltf_png.py and compared with nomination Section 7/photos in cache-ok1-1 (wall texture renders washed in PNG; materials scored from sculpt palette/texture).

Text-only evidence (photos not digitized). Front-gabled brick church, side tower, buttresses, belt course present, but triple facade window is three separate windows, rear apse is a hipped box, wide boxed eaves/green shingles not shown. Regression/detail: side windows regular; no invented dormers; tower pyramid silhouette unverified from text alone.
