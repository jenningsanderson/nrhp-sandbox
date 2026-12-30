---
nrhp_ref: 786926
name: Austin Masonic and Odd Fellows Hall
state: nevada
county: lander
city: Austin
address: 105 Main St.
gers_id: ad94248a-0541-4178-bad6-1f997c4aa1df
overture_version: 1
status: held
held_reason: match margin narrow / footprint identity unsure per judge (footprintProblem
  unsure-match) despite PASS scores
lon: -117.0706336
lat: 39.49264506
eave_height_m: 7.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000756.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000756.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000756
sculpt: sculpt.py
anchor:
  lon: -117.0706336
  lat: 39.49264506
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000dedf450488445dc0cfc023850dbf434020031ebd86445dc0a7d71cd60abf43405eb7add282445dc06fe0c4460fbf43401c94d51984445dc0030af5f411bf434021510da084445dc01b947a6011bf4340dedf450488445dc0cfc023850dbf4340
  bbox:
  - -117.0708018
  - 39.4925182
  - -117.0704848
  - 39.4927355
publishable: false
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: match margin narrow / footprint identity unsure per judge (footprintProblem
    unsure-match) despite PASS scores
  sculptor_agent: 4767858e-1d29-46ac-894c-7559a05957ea
  judge_agent: 78460470-c794-41bb-bf2b-54c6df061e65
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000756 — Austin Masonic and Odd Fellows Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; narrow margin, merged-neighbour rejection flagged. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed)

1867-68 SW-facing two-story brick hall, asphalt-roll front-gable roof ventilators, tall front parapet corbelled dentils recessed signage panels cast-iron vents shaped end corners, five segmental-arched second-story openings (center false window), shed awning corrugated metal on poles over five recessed entry bays brick piers jack arches double-leaf doors, rear stepped parapet shed wing, detached rear outbuilding via deck NOT modelled. Photos 1-2 viewed.

## Match decision

Chosen GERS `ad94248a-0541-4178-bad6-1f997c4aa1df` v1, score 38.2, dist 1.8 m,
area 288.0 m², sources OpenStreetMap. score 38.2 dist1.8m margin4.8; rejected 799.7m2 merged neighbour (score33.4) as oversize multi-building footprint, 288m2 11.3x25.4m fits hall+rear wing.
Anchor = footprint ring vertex-mean (-117.0706336, 39.49264506), never the NRHP point
(-117.07046586999996, 39.49264682300003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.3×25.4 m block on footprint axes
   (u at 126.2°, front at +v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 7.6 m / total 8.8 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — 03000756 Austin Masonic and Odd Fellows Hall

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photo sheet in the
nevada-2026-12-30 tranche1-2 cache, and tranche1-2.json match data.
Note: the PNG renderer ignores wall texture color, so materials were scored
from the sculpt.py WALL/ROOF/TEXTURE palette, not the tan render walls.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Storefront identity is weakened: thin awning poles replace the brick piers between the five recessed entry bays, and the tall parapet is flat rather than shaped/stepped with corbelled dentils; rear stepped parapet is missing.
footprintProblem: unsure-match

## Assessment
Five segmental-arched upper openings with center false window, five entry bays under shed awning, signage panels, brick massing and roof ventilators match Photo 1; footprint margin over merged neighbour is narrow (4.8) though chosen outline fits hall depth.

## Regression / detail checks
Window regularity: strict five-bay rhythm both floors, center false window correctly differentiated. Silhouette: parapet present but unshaped; ventilators read as small chimneys.

## Fix instructions
Optional: add brick piers, shaped parapet profile/dentils and rear stepped parapet; verify match against rejected merged footprint.
