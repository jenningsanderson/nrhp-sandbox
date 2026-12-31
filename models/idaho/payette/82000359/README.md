---
nrhp_ref: '82000359'
name: New Plymouth Congregational Church
state: idaho
county: payette
city: New Plymouth
address: Southwest Ave. between West Park and Plymouth
gers_id: 885d5381-d3dc-4e14-8980-af395735ebde
overture_version: 2
status: finished
held_reason: null
lon: -116.8214385
lat: 43.969018500000004
eave_height_m: 7.8
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000359.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000359.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000359
sculpt: sculpt.py
anchor:
  lon: -116.8214385
  lat: 43.969018500000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cced5eee93345dc09a232bbf0cfc45406de525ff93345dc0158c4aea04fc4540a4a833f790345dc0759483d904fc454003b16ce690345dc0fa2b64ae0cfc4540cced5eee93345dc09a232bbf0cfc4540
  bbox:
  - -116.821533
  - 43.968898
  - -116.821344
  - 43.969139
footprint_problem: none
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000359 — New Plymouth Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

One-and-a-half-story formal Neoclassical Revival church — one tall story on elevated basement — massive stuccoed concrete rectangular structure; monumental outset portico with low-pitched pedimentally treated gable on two-story Tuscan columns; cross gables centred on side elevations; front pediment bed molding, paler stucco, ox-eye window now louvered; plain entablature continues frieze-like around building; facade behind portico three bays demarcated by two-story Tuscan pilasters, tabernacle entrance central bay with floating pediment intersecting shortened round-arched sash above, blind niches flanking with round-arched sashes at auditorium level; side elevations shallow tripartite pilaster bays under cross gables with three round-arched windows, narrow corner bays with two 6-over-1 sash, eleven basement windows along sides. Photo viewed from north: portico columns/pediment, cross gable side, dark stucco.

## Match decision

Chosen 885d5381 v2, named 'Plymouth Congregational Church' (name-sim 0.94), 391.6 m2, 15.1x26.6 m N-S rectangle matching the rectangular church, despite dist 73.3 m — NRHP point is clearly off (southwest of the named church). Rejected nearer unnamed 9deda02d (17.8 m, 32.9x12.4 m long low block east — wrong form for the church) and cbdab5bc (20.9 m, similar), and 3d0d81d6 'New Plymouth High School' merged campus. Name+form convergence over nearest-wrong.
Anchor = footprint ring vertex-mean (-116.8214385, 43.969018500000004), never the NRHP point
(-116.82059943299998, 43.969521963000034). Match confidence: high (exact name/form; point off).

## Model / stages / palette / heights

1. Massing: 15.1x26.6 m stucco block, elevated basement, gable roof ridge N-S, cross gables east/west, monumental north portico pediment on Tuscan columns.
2. Openings: round-arch auditorium sash (facade flanking, side tripartite + corner 6/1), tabernacle entry, ox-eye disc in pediment, basement sash row sides.
3. Refinement: Tuscan columns/pilasters, entablature band, pediment, entry steps.

Heights eave 7.8 m / total 10.6 m: Tall story on elevated basement eave 7.8m/ridge 10.6m from photo; Overture height 4.95m fragmentary.
Wall [0.62, 0.58, 0.5, 1], roof [0.38, 0.35, 0.32, 1], accent [0.86, 0.82, 0.74, 1], texture stucco.
Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. monumental portico triangular pediment with louvered ox-eye disc, entablature seated on Tuscan columns, gable roof behind pediment, side cross-gable bays seated to ground with round-arch tripartite windows, blind niches/tabernacle floating pediment, basement sash row. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in the tranche-2 cache. Scores are massing/openings/features/materials/footprint-fit, each /5. Window triangulation/X outlines in wireframe checks were not counted as modelled mullions; pale window slabs without sash division were scored as openings simplification. Merged/fragmented/unsure-match footprints were capped honestly.

Scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: Monumental portico pediment and ox-eye are flattened into the roof slope and side round-arched windows are small squares, though Tuscan columns, cross gables and basement row are present.
footprintProblem: none

## Independent re-judge — stage-5 (final)

Method: rendered `rounds/stage-5.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination text/photos in cache-tranche2-0, with regression check against the stage-3 judge above. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; merged/fragmented/unsure-match footprints capped (severe inset/fragment <= 2.5).

Final scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: Monumental portico pediment is flattened/low and the dark roof is oversized versus the photo, and the eleven-window basement row is sparse; Tuscan columns, ox-eye, cross gables with triple round-arched windows are present.
footprintProblem: none
Regression: Minor regression vs stage-3: basement windows fewer/smaller; pediment, ox-eye and side round-arched windows improved, no over-complication.
