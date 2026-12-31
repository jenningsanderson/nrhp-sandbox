---
nrhp_ref: '79000808'
name: Payette City Hall and Courthouse
state: idaho
county: payette
city: Payette
address: 3rd Ave. and 8th St.
gers_id: c56bb198-9eb7-4681-90d4-ad3550f8202b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.934558625
lat: 44.07793705
eave_height_m: 8.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000808.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000808.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000808
sculpt: sculpt.py
anchor:
  lon: -116.934558625
  lat: 44.07793705
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000621c12adcb3b5dc0c1da62c8fb09464070dc18f1d33b5dc07f47f9eefb09464070c50fdfd33b5dc02e41a1f9f709464098d3afbecb3b5dc0b16774acf7094640621c12adcb3b5dc0c1da62c8fb094640
  bbox:
  - -116.9348109
  - 44.0778709
  - -116.9343064
  - 44.0780009
footprint_problem: too-big
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79000808 — Payette City Hall and Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story brick Neoclassical Revival building on raised foundation; slightly outset entry bay rises to pedimented cornice; three bays wide and four bays deep, terra-cotta pilasters delineate bays; double-hung sash with terra-cotta flat arches in each bay, first-story windows framed with quoins; facade/central bay round-arched entry with fanlight to double doorway, similar entry at ground level; rectangular, unaltered, no additions. Photo viewed: west front three bays with pedimented centre, long north side four bays, raised basement, hipped/flat roof behind cornice.

## Match decision

Chosen c56bb198 v2, score 90, point-in-footprint, 544.4 m2, 40.3x14.4 m E-W rectangle. Documented 3-bay front x 4-bay depth block modelled inset at west end (24x14.4 m, centre offset -8.2 m from vertex-mean, containing NRHP point); east remainder of footprint demoted to low wing. Rejected 807dbc83 named 'Payette City Hall' 368.8 m south (current city hall, different building — name trap) and b22bd235 merged block south.
Anchor = footprint ring vertex-mean (-116.934558625, 44.07793705), never the NRHP point
(-116.93467744099996, 44.07791279200006). Match confidence: high (point-in; east remainder demoted).

## Model / stages / palette / heights

1. Massing: 24x14.4 m two-story block inset west, raised basement, low hip roof behind pedimented cornice, outset west entry bay, demoted east wing.
2. Openings: west three bays (round-arch entry centre, flat-arch sash), north/south four bays each floor, basement windows.
3. Refinement: terra-cotta pilasters/quoins, cornice/pediment, entry steps, string course.

Heights eave 8.6 m / total 10.2 m: Two stories on raised foundation eave 8.6m/pediment 10.2m from photo; Overture height 4.67m fragmentary.
Wall [0.56, 0.32, 0.24, 1], roof [0.34, 0.31, 0.28, 1], accent [0.86, 0.82, 0.74, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. cornice/entry composition: outset west bay with triangular pediment and gable behind, terra-cotta pilasters, low hip inset behind cornice (not hip+pediment slab), raised basement, demoted east annex articulated with parapet/pilasters/windows; merged cap honest. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (independent-judge HELD)

Hip roof sunk and inset behind a taller cornice band so it no longer reads as a prominent dark hip; entry-bay gable sunk behind pediment; side/front sash widened to paired sash; annex south windows added. Merged footprint cap unchanged. Plain sash materials, openings seated/proud, no floating geometry. `sculpt.py` no-args writes candidate = `rounds/stage-6.gltf`, verified run. Footprint/anchor/FOOTPRINTS unchanged; no new judge scores claimed.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in the tranche-2 cache. Scores are massing/openings/features/materials/footprint-fit, each /5. Window triangulation/X outlines in wireframe checks were not counted as modelled mullions; pale window slabs without sash division were scored as openings simplification. Merged/fragmented/unsure-match footprints were capped honestly.

Scores: 3/3/3/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: Prominent hip roof and small pediment on its slope replace the cornice/pedimented entry-bay composition in the photo, windows are narrow slits, and the east merged remainder is a blank demoted slab.
footprintProblem: merged

## Independent re-judge — stage-5 (final)

Method: rendered `rounds/stage-5.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination text/photos in cache-tranche2-0, with regression check against the stage-3 judge above. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; merged/fragmented/unsure-match footprints capped (severe inset/fragment <= 2.5).

Final scores: 3/3/3.5/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Prominent dark hip roof still replaces the cornice-hidden roof in the photo, side windows are narrow slits, and the east merged remainder remains a demoted one-storey wing, capping footprint fit at 3.
footprintProblem: merged
Regression: No regression vs stage-3: pediment moved onto the entry bay, arched entry/pilasters legible and demoted wing gained windows; hip roof unchanged.

## Independent re-judge — stage-6 (final)

Method: rendered `rounds/stage-6.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination text/photos in cache-tranche2-0, with regression check against the stage-5 judge above. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; merged/fragmented/unsure-match footprints capped (severe inset/fragment <= 2.5).

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Hip roof is sunk behind a taller cornice so it no longer dominates, but it now reads as an inset roof in an open parapet tray and the east merged remainder remains a demoted one-storey wing, capping footprint fit at 3; pedimented entry bay and paired sash match the photo better.
footprintProblem: merged
Regression: No regression vs stage-5: roof prominence reduced, side/front sash widened to paired sash and annex windows added; merged-wing cap unchanged.
