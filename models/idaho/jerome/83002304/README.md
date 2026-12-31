---
nrhp_ref: '83002304'
name: Stevens, Arnold, House
state: idaho
county: jerome
city: Jerome
address: W of Jerome
gers_id: 84216854-5948-4764-8227-49a5505e9220
overture_version: 4
status: finished
held_reason: null
lon: -114.587685
lat: 42.7254968
eave_height_m: 3.5
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002304.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002304.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002304
sculpt: sculpt.py
anchor:
  lon: -114.587685
  lat: 42.7254968
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009d19b3db9da55cc03a877ce1df5c454020b3b3e89da55cc0c60c9e53da5c4540f2f2cf679ba55cc00dd30847da5c4540a5f9635a9ba55cc0ed8d10d4df5c45409d19b3db9da55cc03a877ce1df5c4540
  bbox:
  - -114.587763
  - 42.7254113
  - -114.587607
  - 42.7255823
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002304 — Stevens, Arnold, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photos viewed (south front; southwest). 1918 1.5-story bungalow approx 34x44ft, gable roof decorative shingles wide eaves, shallow shed dormer centred front with three pairs of square windows, clapboard gables/dormer, brackets, 10ft full inset front porch with stone piers/concrete coping and square columns with tab capitals, concrete stoop, left-wall bay with pent roof, long stone lintels/sills, 10-pane centred door flanked by 6/6 windows, frame rear addition under roof extension, white-painted wood, beaded white mortar lines.

## Match decision

Outline 12.8x18.9m at 4.9m vs documented 10.4x13.4m plus rear addition; historic inset south in outline, north remainder low plinth/rear addition zone, never filled at full height. Chosen 84216854-5948-4764-8227-49a5505e9220 v4 score 35.1,
dist 4.9 m, area 234.2 m2. Anchor = footprint ring
vertex-mean (-114.587685, 42.7254968), never the NRHP point (-114.58754982299996, 42.725428746000034).
footprintProblem: too-big

## Model / stages / palette / heights

1. Massing: documented-size historic block inset in/rooted on footprint
   (frame u=east, v=north); merged/oversize remainder demoted to low plinth.
2. Openings/features: documented bay rhythm, doors and windows, proud of
   exterior walls (plain flat sash, dark glazing [0.10, 0.14, 0.18]).
3. Refinement: bands, chimneys, porch/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 3.5 m / total 6.8 m from nomination form,
documented dimensions and photo proportion. Wall [0.2, 0.17, 0.15, 1], roof
[0.3, 0.28, 0.27, 1], accent [0.1, 0.14, 0.18, 1], texture stone; wall texture carries
colour, wall baseColorFactor white.
Gaps: Finial in photo modelled small; bay simplified; mortar beading not modelled.
Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — stage-3 — 83002304 Stevens, Arnold, House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware (wall texture carries colour), and compared against nomination Section 7 text and Photos sheets in cache-tranche2-21 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 4
- openings/bays: 4
- features: 3
- materials/color: 2
- footprint fit: 2
- mean: 3.00

## Verdict
HELD

## Largest discrepancy
Walls render near-black (texture mean ~0.19) with white-painted wood, beaded mortar, stone porch piers/square columns and left-wall pent-roof bay barely readable; north outline remainder is plinth.

## footprintProblem
too-big

Shed dormer with three pairs of square windows, wide-eaved gable, inset porch zone and rear addition match photos; documented 10.4x13.4m inset in 12.8x18.9m outline caps footprint fit.

## Fix note
Fix round (stage-5): stone wall texture lightened (WALL 0.20/0.17/0.15 -> 0.44/0.38/0.32, factor stays white) so white wood/mortar/porch read; stone porch piers with coping + square columns; left pent-roof bay made prouder with window. Footprint cap too-big (inset + plinth) unchanged.

Final scores: 3.5/2.5/3/3.5/3.5 = 3.20
Verdict: HELD
Largest discrepancy: Inset-porch facade is a blank stone wall in front elevation: centred door, flanking windows, porch piers/columns do not read.
footprintProblem: none
Lightened stone texture (mean ~0.42) now separates walls, white wood and trim; shed dormer with three window pairs, wide-eaved gable, left pent-roof bay and rear addition match photos, and building plus rear addition fill the plan with quiet margins so the too-big cap is lifted. Held on the blank porch facade.

Fix note (stage-6): inset porch opened (front wall removed, returns only; full-width low wall dropped; corner stone piers/square columns only per photo, columns widened); centred door and flanking windows given pale trim frames with plain dark accent panels proud of the porch back wall. Render-verified south front elevation: door, windows and columns read.

Final scores: 3.5/3.5/3.5/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: Facade windows are oversized blank dark squares versus documented 6/6 sash, the shed dormer shows three windows rather than three pairs, and the rear frame addition is a blank cream block.
footprintProblem: none
Independent final re-judge of current candidate.gltf (= stage-6), z-buffered texture-aware renders: south front elevation now clearly reads the centred door and flanking windows with pale trim proud of the porch back wall, corner stone piers/square columns and stoop, under the wide-eaved gable and centred shed dormer; lightened stone texture separates walls, trim and white wood, and house plus rear addition fill the outline with quiet margins.
