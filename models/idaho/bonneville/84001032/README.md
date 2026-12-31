---
nrhp_ref: '84001032'
name: Bonneville Hotel
state: idaho
county: bonneville
city: Idaho Falls
address: 400 Blk W. C St.
gers_id: d960b052-2fb5-4ce1-b9aa-21855a16a135
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0395024
lat: 43.4947413
eave_height_m: 16.2
total_height_m: 19.65
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001032.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001032.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001032
sculpt: sculpt.py
anchor:
  lon: -112.0395024
  lat: 43.4947413
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000010be41c582025cc0c2ba963556bf454067953e1988025cc0ba19c9795abf45407750e4a48b025cc0ad003a2751bf45402079e75086025cc0b5a107e34cbf454010be41c582025cc0c2ba963556bf4540
  bbox:
  - -112.0397732
  - 43.4945339
  - -112.0392316
  - 43.4949486
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84001032 — Bonneville Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf`, `stage-6.gltf` (= candidate; stage-4 was the judge gate on stage-3 geometry).
Status held: independent judge final stage-5 3.40 HELD (stage-3 3/4/3/3/4 = 3.40 HELD), footprintProblem: none; stage-6 fix applied, awaiting independent re-judge.

## Evidence (Section 7 read; Photos PDF viewed)

1927 five-story brick-veneer hotel, red tiled mansard sections, inset above first floor south, denticulated cornice above three floors 6/1 sash, second story round-arched 1/1 sash, stone band, storefronts, balconettes 2nd/4th, south 11 bays east 10, walls above mansard east/SE/SW tower-like corners, 1951 five-story rear addition. Photo from south.

## Match decision

Exact-name point-in-footprint score115, 36.1x30.0m rectangle incl rear addition; modelled as one hotel block, mansard inset. Rejected county annex/elections.
Candidate score 115.0, dist 0.0m, area 1077.4m2, evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Bonneville Hotel'"].
Anchor = footprint ring vertex-mean (-112.0395024, 43.4947413), never the NRHP point [-112.03946727899995, 43.49460361200005].

## Model / stages / palette / heights

1. Massing: footprint-rooted block 36.2x30.0 m on footprint axes (u at 61deg, see sculpt.py),
   roof/tower massing per nomination; merged/addition extents inset/demoted as noted.
2. Openings/features: plain dark sash/arch/gothic openings, bay rhythm per Section 7/photos;
   no X/star/diamond muntins, no invented grids.
3. Refinement: bands/cornices, chimneys seated on roof, porch/balcony/steps, towers as documented;
   lettering not modelled.

Heights eave 16.2 m / total 18.6 m from nomination stories/dimensions and photo proportion.
Wall [0.56,0.36,0.27,1], roof [0.45,0.18,0.12,1], accent [0.10, 0.14, 0.18, 1] (dark glazing), texture brick — documented material colours, plain write_model, wall texture coloured from WALL (no beige stage texture).
Gaps: Mansard as hip roof inset; balconettes as small slabs; signage not modelled. Unseen elevations plain from footprint/text; B&W photos do not document paint colour where nomination is silent. Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (judge largest discrepancy)

Truncated red-tile mansard over inset upper walls with small windows and dark flat cap (not a full hip), full-height tower-like SW/SE/NE corners above mansard with trim bands/caps and tower windows, expanded balconettes with rails/brackets, paler brick vs deeper tile.

## Stage-6 fix (judge final largest discrepancy)

Mansard rebuilt as steep red-tile band from cornice edge (16.2 m) up/in to inset upper walls (set back 1.9 m, to 19.0 m with real windows and trim coping; set-back tile-toned flat cap, no black roof); dormers with windows pierce mansard slope south+east; SW/SE/NE tower-like corners widened to 4.65 m, full-height to 19.35 m with trim bands, tile caps and windows on south/east faces at every floor; stray full-wrap side bands removed (stone/cornice bands now south+east only, seated on windowed facades); east ground-floor and west plain windows added; paler brick vs deeper tile. footprintProblem: none.

## Judge reviews

# Independent judge — 84001032 Bonneville Hotel

Independent critical judge (did not sculpt this model). Stage-3 candidate rendered
at 4 rotations (0/90/180/270) and compared against the nomination Section 7 text
and Photos sheet in cache-tranche2-9, plus sculpt.py geometry/materials (the
painter renderer's ordering hides some openings behind wall triangles, so opening
counts were verified from geometry calls). No sculpt.py/README edits.
Pass bar: mean>=3.5, no category<3, footprint>=3; too-big/unsure-match footprint capped at 2.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Red-tile mansard is modelled as a full inset hip roof with no inset upper walls, and the east/SE/SW tower-like corners are token caps; balconettes are only three small slabs.
footprintProblem: none

Five-story 36x30 m exact-name block with eleven south bays, arched second story, storefronts, nine east bays and cornice/stone bands matches the south photo's rhythm; brick and tile colours merge into one red mass.

Final scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Mansard is now a truncated red band but reads as a flat black roof with token corner caps, not inset upper walls with full-height east/SE/SW tower-like corners as in the photo; side bands float on blank walls.
footprintProblem: none

Final scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: Steep mansard band with dormers and inset upper walls improves the facade, but the tile-toned flat cap reads as a full red flat roof and the SE/SW/east corners remain token capped slabs, not projecting tower-like massings as in the photo.
footprintProblem: none
