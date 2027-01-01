---
nrhp_ref: 93000413
name: Willows School
state: colorado
county: custer
city: Westcliffe
address: Willows Ln. (Co. Rd. 141) between Muddy Ln. (Co. Rd. 155) and Schoolfield
  Rd. (Co. Rd. 328)
gers_id: 7b128a20-1e43-49ad-ba37-f804f6373d06
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.5379135
lat: 38.1106665
eave_height_m: 3.8
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000413.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000413.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000413
sculpt: sculpt.py
anchor:
  lon: -105.5379135
  lat: 38.1106665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000074b33f506e625ac067d5e76a2b0e434074b33f506e625ac0df6dde38290e434064963d096c625ac0df6dde38290e434064963d096c625ac067d5e76a2b0e434074b33f506e625ac067d5e76a2b0e4340
  bbox:
  - -105.537983
  - 38.110633
  - -105.537844
  - 38.1107
publishable: false
footprint_problem: footprint
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000413 — Willows School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (text+photos)

20x40 ft single-story wood-frame front-gable school, white lap siding brown trim, rubble/concrete foundation, corrugated metal over wood shingle, central entrance with concrete platform/steps, decorative crown, wooden bell tower with gabled roof set back from facade. Photo 1 viewed (distant).

## Match decision

Chosen GERS `7b128a20-1e43-49ad-ba37-f804f6373d06` v1, score 38.0, dist 2.0 m,
area 90.6 m², name None, sources ['OpenStreetMap']. score38 dist2m.
Anchor = footprint ring vertex-mean (-105.5379135, 38.1106665), never the NRHP point [-105.53793028499996, 38.11071800900004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.4×12.2 m block on footprint axes (u at 90.0°,
   front at +v), gable_v roof, eave 3.8 m / total 6.0 m.
2. Openings/features: 1 front bays, 1 floor(s), features: belfry porch.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.92, 0.9, 0.85, 1] roof [0.25, 0.24, 0.26, 1],
   texture wood. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 93000413 Willows School

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. Photo 1 viewed (distant); wall texture not base-color in renderer, palette from README.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 3.5/3/2.5/3/3.5 = 3.10
Verdict: HELD
Largest discrepancy: Wooden bell tower with gabled roof set back from facade and decorative crown/central entrance platform are not legible in render (porch fragment at edge only); front-gable one-room massing itself reads correctly.
footprintProblem: footprint 7.4x12.2m vs text 6.1x12.2m, close
