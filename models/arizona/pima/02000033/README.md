---
nrhp_ref: '02000033'
name: Arizona Daily Star Building
state: arizona
county: pima
city: Tucson
address: 30 N. Church Ave.
gers_id: 9a305503-0fdc-4d5e-a076-efd6ccf207b0
overture_version: 1
status: held
held_reason: 'identity_held: NRHP point offset ~187m north of named footprint; identity
  rests on exact Overture name + 20x12m two-part-block size'
lon: -110.97223957
lat: 32.22213777
eave_height_m: 8.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000033.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000033.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000033
sculpt: sculpt.py
anchor:
  lon: -110.97223957
  lat: 32.22213777
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000060000000ce313573abe5bc08c3dc5bb6d1c4040a1d634ef38be5bc0b646a9296e1c40403152393737be5bc03881e9b46e1c404055281c8b37be5bc0676fdf59711c40409bf91faa3abe5bc0266ce45f701c40400ce313573abe5bc08c3dc5bb6d1c4040
  bbox:
  - -110.9723306
  - 32.2220988
  - -110.9721201
  - 32.2222092
publishable: false
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: 'identity_held: NRHP point offset ~187m north of named footprint; identity
    rests on exact Overture name + 20x12m two-part-block size'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000033 — Arizona Daily Star Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

1883 two-story brick Italianate two-part commercial block, plastered brick, stone foundation, asphalt roof, four-bay storefront with cast-iron columns/transoms, four tall narrow segmental-arched 1/1 upper windows with plastered frames/hoods, belt course, recessed panels, bracketed cornice/dentils, symmetrical stepped false-front parapet. Section 7 read; Photos PDF fetched, text-led (photo pages not rendered).

## Match decision

Chosen GERS `9a305503-0fdc-4d5e-a076-efd6ccf207b0` v1, score 25.0, dist 186.9 m,
area 166.4 m², sources OpenStreetMap, Overture name 'Arizona Daily Star Building'.
identity reassigned by exact name: chosen 'Arizona Daily Star Building' footprint 186.9m from offset NRHP point, area 166.4m2, height 9m; nearer Transamerica Building (36.1m, 1997.5m2, 47m) explicitly rejected as wrong building. identity_held: NRHP point offset ~187m north of named footprint; identity rests on exact Overture name + 20x12m two-part-block size.
Anchor = footprint ring vertex-mean (-110.97223957, 32.22213777), never the NRHP point
(-110.97273623099994, 32.22383473900004).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled block 12.5×16 m on footprint axes
   (u at 90°), roof/tower/porch massing per nomination (see sculpt.py).
2. Openings/features: bay rhythm, doors and windows on modelled walls per Section 7;
   defining porch/arcade/tower/parapet/marquee/ramada/balcony features as documented.
3. Refinement: bands/cornices, columns, rails, steps and documented signage bands
   (lettering not modelled); no unevidenced chimneys/dormers.

Palette wall [0.62, 0.3, 0.22, 1], roof [0.35, 0.32, 0.3, 1], accent [0.92, 0.85, 0.72, 1], texture brick —
chosen to read as documented material, not generic tan. Heights eave 8.6 m /
total 9.6 m from nomination stories/dimensions and proportion.
Gaps/inference: unseen elevations follow documented rhythm; merged/oversize
footprints shrunk to documented dimensions centred in footprint where noted.
Mapillary not used — NPS text (and photos where digitized) were the evidence base;
photo-render limits are stated in Evidence above.

## Judge reviews

# Judge review — 02000033 Arizona Daily Star Building (Pima County, tranche az7-0)

Separate critical judge (never the sculptor). Evidence: nomination Section 7 text and Photos PDF from cache-az7-0 (text-only where photos not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py build() and README palette (renderer is tan/texture-blind, so materials scored from palette/README). Scores are massing/openings/features/materials/footprint-fit.

Scores: 4/4/3/3/4 = 3.60
Verdict: PASS
Largest discrepancy: cast-iron storefront columns/transoms and dentilled bracketed cornice are only suggested, and the plastered-brick facade reads too red-brown.
footprintProblem: none

Critique: Two-story two-part block, four segmental-arched upper windows over four storefront bays, belt course, brackets and stepped false-front parapet match Section 7 and the front photo. Identity: NRHP point is ~187 m north, but the exact-name Overture footprint and 20x12 m size converge and the nearer Transamerica tower was rightly rejected, so footprint fit is scored on the named building, identity_held noted. Materials: asphalt roof and cream accent right, wall should be paler plastered brick.

Regression/detail check: Openings are regular and aligned bay-over-bay with no shard/overlap regression on the front; silhouette check: stepped parapet present but shallow, no signage invented.
