---
nrhp_ref: 786925
name: St. George's Episcopal Church
state: nevada
county: lander
city: Austin
address: 156 Main St.
gers_id: 4f56fff0-6cd5-43b6-9a68-ba7c50ad949b
overture_version: 1
status: finished
held_reason: null
lon: -117.069709675
lat: 39.490896774999996
eave_height_m: 5.0
total_height_m: 13.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000755.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000755.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000755
sculpt: sculpt.py
anchor:
  lon: -117.069709675
  lat: 39.490896774999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a033695375445dc07a8f334dd8be434057a945e977445dc093814de7d4be4340c3a7efeb76445dc0f9669b1bd3be434042d2a75574445dc074345882d6be4340a033695375445dc07a8f334dd8be4340
  bbox:
  - -117.0698188
  - 39.4908175
  - -117.0696005
  - 39.490976
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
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

# 03000755 — St. George's Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1877-78 NE-facing Gothic Revival tan-brick church, one-story nave, metal front-gable roof flared eaves, two-story bell tower east front corner with buttresses, paired 2/2 lancet windows quatrefoil recesses, louvered belfry, bracketed cornice dogtooth band, spire cross finial flared base gabled trefoil vents, centered double-leaf entry gabled stoop, bricked lancet above, side 4/4 lancet windows buttresses belt courses, rear flue. Photos 1-3 viewed.

## Match decision

Chosen GERS `4f56fff0-6cd5-43b6-9a68-ba7c50ad949b` v1, score 58.1, dist 5.9 m,
area 142.3 m², sources OpenStreetMap. score 58.1 name-sim0.96 dist5.9m margin38.4; 8.0x17.8m nave+tower rectangle.
Anchor = footprint ring vertex-mean (-117.069709675, 39.490896774999996), never the NRHP point
(-117.06953380499999, 39.49093536500004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.0×17.8 m block on footprint axes
   (u at -49.8°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 5.0 m / total 13.0 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 03000755 St. George's Episcopal Church

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photo sheet in the
nevada-2026-12-30 tranche1-2 cache, and tranche1-2.json match data.
Note: the PNG renderer ignores wall texture color, so materials were scored
from the sculpt.py WALL/ROOF/TEXTURE palette, not the tan render walls.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Tower/spire detail is plain: pyramid spire lacks flared base, gabled trefoil vents, quatrefoil recesses, dogtooth band and paired lancet subdivision; buttresses can collide visually with side lancets.
footprintProblem: none

## Assessment
Tan-brick nave, dark front-gable roof, east corner tower with cross, gabled entry stoop, bricked gable lancet and four lancets per side match Photos 1-2.

## Regression / detail checks
Window regularity: lancets evenly spaced, consistent pointed form. Silhouette: cross finial present (not a generic spire tip), rear flue present; spire profile too plain/steep-sided.

## Fix instructions
Optional: add spire flare/vents, paired-lancet mullions, dogtooth/belt-course detail; offset buttresses between windows.
