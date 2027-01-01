---
nrhp_ref: 07000915
name: Woodward Federal Courthouse and Post Office
state: oklahoma
county: woodward
city: Woodward
address: 1023 10th St.
gers_id: eb4b4c37-af46-4e52-8f27-e49e3c713273
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -99.3922165
lat: 36.436251
eave_height_m: 8.7
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000915.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000915.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000915
sculpt: sculpt.py
anchor:
  lon: -99.3922165
  lat: 36.436251
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006519e25817d958c0d55c6e30d43742406519e25817d958c0137cd3f4d9374240682096cd1cd958c0137cd3f4d9374240682096cd1cd958c0d55c6e30d43742406519e25817d958c0d55c6e30d4374240
  bbox:
  - -99.392383
  - 36.436163
  - -99.39205
  - 36.436339
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 07000915 — Woodward Federal Courthouse and Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): five enlarged round-arch south openings with bay pilasters between (not on) arches for seven-bay rhythm, steeper flat-topped hip, legible basement/belt course/cornice, east lower bays, larger north windows, flagpole based at SW corner; addressing judge largest discrepancy (south facade rhythm illegible).
Status held: awaiting independent judge; stage-5 fix candidate awaiting re-judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1921 two-story yellow-brick Renaissance Revival federal courthouse/post office on basement, flat-topped hipped roof (slate replaced asphalt), south main facade symmetrical seven bays with five round-arch first-floor openings (center double entry + sidelights/transom/fanlight, flanking mimicking window bays), 6/6 and 8/8 wood sash flat lintels, belt course basement/first floor, west five 8/8 first / four + paired louvered vents second, north loading-dock projection 16x9.5ft flat roof + large courtroom/post-office windows, east secondary entry five bays, large brick chimney rear slope, flagpole SW corner, radio tower center roof. Photos 1-2 viewed.

## Match decision

Chosen GERS `eb4b4c37-af46-4e52-8f27-e49e3c713273` v1, score 90.0, dist 0.0 m,
area 580.2 m², sources OpenStreetMap. score 90.0 point-in-footprint, margin 73.9; 29.8x19.5m rectangle, long axis E-W paralleling Main St per text.
Anchor = footprint ring vertex-mean (-99.39221650, 36.43625100), never the NRHP point
(-99.39232634099994, 36.43622925200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°),
   roof/tower/dome massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, columns/porch/marquee/signage/chimneys as
   documented; lettering not modelled.

Heights eave 8.7 m / total 11.3 m from nomination storeys and
photo proportion (see sculpt.py SPEC note). Palette wall [0.72, 0.56, 0.34],
roof [0.34, 0.32, 0.31], accent [0.2, 0.24, 0.3], texture brick.
Gaps/inference are flagged in held_reason and match decision above; unseen
elevations follow the documented rhythm. Mapillary not used — NPS text/photos
were sufficient.

## Judge reviews

# Judge review — 07000915 Woodward Federal Courthouse and Post Office

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: south seven-bay facade with five round-arch openings is only partially legible: diagonal wall planes obscure bays and the symmetrical rhythm breaks down
footprintProblem: none

Independent judge (separate from sculptor), cache-ok1-0. Compared candidate.gltf render
(render-judge-07000915.png in cache) against cached NPS nomination Section 7 text and
Photos sheet. Score order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3). Materials scored
from documented palette/texture in sculpt.py/README where the render washes wall
texture to tan.

Exact rectangular footprint, two-story yellow-brick palette, flat-topped hip roof, chimney, radio mast and detached flagpole are present. Roof pitch reads too shallow/slab-like, belt course and basement are weak, east/west/north bay counts and loading dock are not clearly differentiated, and the flagpole floats away from the SW corner. Regression/detail: restore regular 6/6 and 8/8 sash rectangles and five-arch rhythm; keep chimney/flagpole as documented silhouette details.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3.5/3/3/4 = 3.30
Verdict: HELD
Largest discrepancy: south seven-bay/five-arch rhythm improved but diagonal wall planes still obscure bays; roof pitch shallow/slab-like and side elevations undifferentiated
footprintProblem: none
Re-judge (separate): stage-5 render (candidate.gltf absent, rounds/stage-5.gltf rendered) vs cached NPS photo/Section 7 (cache-ok1-0). Arches, basement band, chimney, mast and flagpole present. Regression vs stage-3: sash/arch rhythm more regular, documented silhouette details kept, none invented.
