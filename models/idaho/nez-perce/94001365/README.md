---
nrhp_ref: '94001365'
name: Hester, Patrick J. and Lydia, House
state: idaho
county: nez-perce
city: Lewiston
address: 1622 Fifteenth Ave.
gers_id: 625b9018-6666-4b37-8147-bc2542f63e60
overture_version: 4
status: finished
held_reason: null
lon: -117.008402267
lat: 46.404793867
eave_height_m: 7.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001365.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001365.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001365
sculpt: sculpt.py
anchor:
  lon: -117.008402267
  lat: 46.404793867
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000857d3b8988405dc02ed681bdd3334740bfff45868b405dc0e1dc15b0d3334740dc4603788b405dc06172fe81cd334740e426b4f688405dc0f02ce68ccd33474061a4bcfb88405dc00d26b49bcf3347401f42018088405dc0cb64389ecf334740857d3b8988405dc02ed681bdd3334740
  bbox:
  - -117.0085159
  - 46.4047091
  - -117.0083313
  - 46.4048993
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 94001365 — Hester, Patrick J. and Lydia, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

2.5-story, stone foundation, asphalt roof, steep hipped roof broken by gables east/west/south/NE corner, slightly flared eaves/gable ends, small north dormer exaggerating flare, one-story porch across north facade curving NE corner to projecting east bay, coupled Roman Doric fluted columns, turned balusters, broad pediment over door, seven steps, enclosed rear south porch, Palladian windows all gable ends, north door transom/sidelights, aluminum clapboard siding, interior chimney east slope. Photo: steep hip, NE gable, porch.

## Match decision

Chosen 625b9018 v4 score90 point-in-footprint area276m2. Duplicate-claim note: also 2nd candidate for Asposas 94001366 (28.5) — grouped there as rejected, this ref owns it. Rejected d3070360 (Asposas).
Anchor = footprint ring vertex-mean (-117.008402267, 46.404793867), never the NRHP point
(-117.00840485799995, 46.40480133500006). Overture 2026-12-16.0, GERS 625b9018-6666-4b37-8147-bc2542f63e60 v4,
score 90.0, dist 0.0m, area 276.2m2.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) 14.0x20.9 m frame u at 0.7° (see sculpt.py), roof/tower massing per nomination. Front north +v; main block north/center, rear enclosed porch south demoted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 7.0 m / total 10.8 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.84, 0.8, 0.7, 1], roof [0.36, 0.32, 0.3, 1], accent [0.93, 0.9, 0.84, 1], texture clapboard.
Gaps: rear/side extents and exact bay counts where nomination/photos are silent are
conservative; Mapillary not used — nomination text/photos (or SHPO substitute) were sufficient.

## Judge reviews

# Independent judge — 94001365

Independent judge (did not sculpt this model). Rendered stage-3 in 4 rotations
(yaw 0/90/180/270, subdivided painter render with texture-average wall colour)
and compared against nomination Section 7 text and Photos in
cache-tranche2-6 (SHPO substitute for 100007013) and the README match record.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3. Caps applied for
floating/detached elements, wrong roof material, and assumptive/merged
footprints.

Scores: 4/3/4/4/5 = 4.00
Verdict: PASS
Largest discrepancy: Rear enclosed porch is an overscaled flat-roofed slab; Palladian gable windows weak.
footprintProblem: none — point-in-footprint, area 276m2

Steep hipped roof with gables, north porch with columns/steps/pediment and chimney match photo.
