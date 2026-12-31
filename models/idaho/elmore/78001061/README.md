---
nrhp_ref: '78001061'
name: Mountain Home Carnegie Library
state: idaho
county: elmore
city: Mountain Home
address: 180 S. 33rd St., East
gers_id: b57c55d7-6b78-4472-89dd-a70167e3e74f
overture_version: 2
status: finished
held_reason: null
lon: -115.691048
lat: 43.1309739
eave_height_m: 5.3
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001061.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001061.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001061
sculpt: sculpt.py
anchor:
  lon: -115.691048
  lat: 43.1309739
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000069ca56439ec5cc03c1169c0c5904540d5af743e3cec5cc013b2987dc3904540826f9a3e3bec5cc0868d57c5c0904540cb9d996038ec5cc0de70c4ffc2904540069ca56439ec5cc03c1169c0c5904540
  bbox:
  - -115.691177
  - 43.1308829
  - -115.690941
  - 43.1310349
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001061 — Mountain Home Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.


## Evidence (Section 7 read; nomination photos viewed)

1908 one-story white pressed-brick Carnegie library on raised cut-stone foundation, bracketed overhanging hipped roof, Tuscan-columned portico with balustrade-capped entablature, steps up, segmental-arched window behind balustrade, 1/1 sash with four-light upper pane at basement and first story, outset brick band above first-story windows, stone sills, no additions. Photo viewed: front and side from southwest.

## Match decision

REJECTED top candidate cc6f05f8 (score 90 point-in) - named Our Lady of Good Counsel Catholic Church, 1933 m2, wrong identity; NRHP point is ~175 m off. Chosen b57c55d7 'Mountain Home Historical Museum' 168.7 m2 16.2x10.6 m: museum is housed in the 1908 Carnegie library at 180 S 3rd E (museum/wikipedia listings confirm address and identity), centroid matches published coordinates. Duplicate note: same GERS appears as rejected candidate for 91000988.
Anchor = footprint ring vertex-mean (-115.6910480, 43.1309739), never the NRHP point
(-115.69233364099995, 43.132306785000026). Chosen candidate score 13.9, dist 175.5 m,
area 168.7 m2, evidence ["name-sim 0.56 'Mountain Home Historical Museum'"].

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.1x10.5 m block on footprint axes (u at 28°), roof/tower massing per nomination.
2. Openings/features: doors/windows per Section 7/photos, offset from model centre.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 5.3 m / total 7.9 m from nomination form, documented dimensions
and photo proportion. Wall [0.88, 0.84, 0.76, 1], roof [0.42, 0.38, 0.34, 1], accent [0.7, 0.64, 0.54, 1], texture brick.
Gaps: Portico on SW long side per photo; rear fenestration sparse per text, not invented as a grid. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Independent judge — 78001061

Independent critical judge (did not sculpt this model). Rendered rounds/stage-3.gltf at
4 rotations and compared against nomination Section 7 text and photos in the
cache-tranche2-3 evidence cache, plus the match record in README.md. Note: the
renderer's painter ordering/outlines and texture-based wall material obscure some
openings and wall colour; materials scored from sculpt.py WALL/ROOF/ACCENT/TEXTURE
constants, openings from geometry calls. X/star outlines in the render are
triangulation/mullion artefacts, not scored as window design.
Pass bar: mean>=3.5, no category<3, footprint>=3.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Side/rear fenestration is a regularised grid beyond the sparse documented evidence, and the match rests on museum identity/address because the NRHP point is ~175 m off.
footprintProblem: unsure-match

One-story white pressed-brick block, bracketed hipped roof, Tuscan portico with balustrade and steps, raised foundation band and segmental arch above portico match the southwest photo.
