---
nrhp_ref: 1311524
name: Bridges, H. Styles, House
state: new-hampshire
county: merrimack
city: Concord
address: 21 Mountain Rd.
gers_id: 13ebf0bd-8dc2-4f44-8c15-466fe11c67e8
overture_version: 1
status: held
lon: -71.5377945
lat: 43.2388507
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001444.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001444.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001444
sculpt: sculpt.py
anchor:
  lon: -71.5377945
  lat: 43.2388507
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000012bef73768e251c0bb9c1210939e4540e8dced7a69e251c00dc347c4949e45409468c9e369e251c09692e524949e454081afe8d66be251c0b343fcc3969e4540f1d4230d6ee251c06dffca4a939e4540637c98bd6ce251c07ae1ce85919e45403412a1116ce251c056d7a19a929e45405245f12a6be251c039f24064919e454022a7afe76be251c0ec884336909e4540e7a8a3e36ae251c0bd38f1d58e9e454012bef73768e251c0bb9c1210939e4540
  bbox:
  - -71.537967
  - 43.238734
  - -71.537611
  - 43.238976
publishable: false
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held (merrimack-0 assumptive): assumptive complex
  score 0.1, polygon overlap 0, 120m from centroid; verify identity before any pass,
  footprint fit 2 (JUDGE stage-5 re-judge)'
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held (merrimack-0 assumptive): assumptive
    complex score 0.1, polygon overlap 0, 120m from centroid; verify identity before
    any pass, footprint fit 2 (JUDGE stage-5 re-judge)'
  sculptor_agent: 82f003b5-58c0-47ff-8a6a-9da2d04a24b0
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001444 — Bridges, H. Styles, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held awaiting independent judge; no judge scores claimed.
Identity: assumptive (polygon set; house+wing+barn complex).

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Bridges House c.1835, two-and-a-half-story brick dwelling 40x23ft, symmetrical five-bay facade centre doorway eight-panel door pilasters/sidelights, 9/6 sash both stories, ogee eaves cornices, east+west end brick chimneys through ridge, east end two windows/story flanking chimney with triangular gable recess/raking cornice, west end door+window, one-story flat-roof sun porch west end, rear kitchen wing north 20ft to barn, hip dining extension, four rear second-story windows, centre north-slope gable dormer, American-bond brick, split granite foundation. Photo viewed (front five-bay brick, shutters, white door).

## Match decision

Chosen GERS `13ebf0bd-8dc2-4f44-8c15-466fe11c67e8` v1, score 0.1, dist 120.3 m,
area 343.3 m², sources OpenStreetMap.
Polygon candidate set: chosen 13ebf0bd 343.3m2 SW complex (house southern strip depth 6.9m = 23ft, kitchen connector, barn north block) despite polygon-overlap 0.00/score0.1, dist120.3m from polygon centroid. REJECTED shed 2fe47182 9.5m2, c958b26d 74.8m2 square east building, 24348ee0 166.7m2 east building as neighbours/outbuildings not 40x23ft brick house+wing+barn. identity_held: assumptive complex convergence.
Anchor = footprint ring vertex-mean (-71.5377945, 43.2388507), never the NRHP point
(-71.53888226532948, 43.23975095499092).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (u at 47.2°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps/sign/semaphore as documented; lettering not modelled.
5. Fix round (judge largest discrepancy): barn shrunk/lowered inside footprint and separated in pale accent material from brick house, regular barn openings and kitchen-link windows added; identity remains assumptive (unfixable in geometry, house at documented 40x23 ft).

Heights eave 6.4 m / total 9.2 m. Eave 6.4m/ridge 9.2m from 2.5-story 40x23ft form and photo proportion.
Unseen elevations follow the documented rhythm; merged-footprint subdivisions
and assumptive identity are flagged above. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge review — 05001444 Bridges, H. Styles, House
Judge agent: separate judge (session 0495193e-2956-499a-8070-784d2540f5b3)
Scores: M/O/F/Mat/FP = 3/4/3/3/2 = 3.00
Final scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Assumptive complex (score 0.1, polygon overlap 0) with oversized brick barn block; verify identity and separate barn material/massing from house.
footprintProblem: unsure-match
Brick five-bay house, centre door, shutters, end chimneys, sun porch and north dormer match front photo/Section 7.
House strip depth equals 23ft, but 16x8.8m barn dominates and shares house brick wall material; kitchen/dining links are schematic.
Identity scrutiny fails pass bar: chosen complex is 120m from polygon centroid with no overlap, despite rejected neighbours.

## Re-judge after stage 5
Re-judge scores: 3/4/3/3/2 = 3.00
Verdict: HELD
Largest discrepancy: Identity still assumptive (score 0.1, polygon overlap 0, 120 m from centroid); verify match before any pass.
footprintProblem: unsure-match
Barn is smaller, lower, and pale-board separated from the brick 40x23 ft house, with regular barn/kitchen openings added.
Barn still dominates the silhouette and is disconnected from the kitchen link by a gap; pale barn colour is undocumented. No mean improvement from prior 3.00; no regression in house bay rhythm.
