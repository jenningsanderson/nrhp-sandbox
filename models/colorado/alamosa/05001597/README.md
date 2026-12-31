---
nrhp_ref: 05001597
name: Howard Store
state: colorado
county: alamosa
city: Hooper
address: 8681 Main St.
gers_id: b18c8bee-f384-4bf7-a578-e7fd47ec8c4c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.877519525
lat: 37.746486175
eave_height_m: 4.2
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001597.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001597.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001597
sculpt: sculpt.py
anchor:
  lon: -105.877519525
  lat: 37.746486175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009edd109928785ac0a50a90b28fdf4240d3495b012a785ac0694e03ab8fdf4240448f73f629785ac0addfa7058adf424045c3bd8d28785ac054dc5d0c8adf42409edd109928785ac0a50a90b28fdf4240
  bbox:
  - -105.8775638
  - 37.7463996
  - -105.8774752
  - 37.7465728
publishable: false
footprint_problem: footprint
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001597 — Howard Store

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

1891 false-front commercial store 2165 sq ft elongated 24-4x88-5ft wood frame 2 gabled sections corrugated metal roofs, square brick chimney + gabled cupola on ridge, wood false front decorative cornice brackets, recessed central double doors angled bays plate glass, shed awning. Photo 1 viewed: white false-front store.

## Match decision

Chosen GERS `b18c8bee-f384-4bf7-a578-e7fd47ec8c4c` v1, score 90.0, dist 0.0 m,
area 144.8 m², name None, sources ['OpenStreetMap']. point-in score90.
Anchor = footprint ring vertex-mean (-105.877519525, 37.746486175), never the NRHP point [-105.87752827299994, 37.74648003300007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.6×19.1 m block on footprint axes (u at 0.7°,
   front at +v), gable_u roof, eave 4.2 m / total 6.2 m.
2. Openings/features: 3 front bays, 1 floor(s), features: falsefront porch chimney.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.92, 0.9, 0.85, 1] roof [0.35, 0.35, 0.38, 1],
   texture wood/metal. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 05001597 Howard Store

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: False front reads, but recessed central double doors with angled plate-glass bays and shed awning are compressed at the far end, gabled ridge cupola missing, and length is truncated vs text.
footprintProblem: footprint 19.1x7.6m truncated vs text 27x7.4m
