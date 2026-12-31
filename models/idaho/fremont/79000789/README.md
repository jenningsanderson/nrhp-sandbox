---
nrhp_ref: '79000789'
name: Fremont County Courthouse
state: idaho
county: fremont
city: St. Anthony
address: 151 W. 1st St., N.
gers_id: 1947ff17-4c6d-4cc8-87e4-11b98e7a3f87
overture_version: 4
status: finished
held_reason: null
lon: -111.68451056666667
lat: 43.96776461111111
eave_height_m: 9.6
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000789.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000789.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000789
sculpt: sculpt.py
anchor:
  lon: -111.68451056666667
  lat: 43.96776461111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000013000000315ef3aaceeb5bc0e4486760e4fb4540062ffa0ad2eb5bc0260ae35de4fb4540a60fb809d2eb5bc0f3ee2312e0fb45407c8ad294d3eb5bc05e2f4d11e0fb4540b22a6794d3eb5bc06b11514cdefb454047d6d0bcd2eb5bc0ffd0274ddefb454053115d06d2eb5bc09490fe4ddefb454089b1f105d2eb5bc01e7a41fadcfb45409bddff6cd0eb5bc05f3bbdf7dcfb4540f5faeeb1cfeb5bc047f9eefbdcfb4540a3d75537cdeb5bc05331df0bddfb45400919c8b3cbeb5bc0063873fedcfb4540d37833b4cbeb5bc0edc15a6bdefb454086f5903acbeb5bc0edc15a6bdefb45405155fc3acbeb5bc08efba078dffb4540e514d33bcbeb5bc0922232ace2fb45401523a69fcbeb5bc0922232ace2fb4540df8211a0cbeb5bc00ec81462e4fb4540315ef3aaceeb5bc0e4486760e4fb4540
  bbox:
  - -111.6847889
  - 43.9676809
  - -111.6842791
  - 43.9679072
footprint_problem: too-big
publishable: true
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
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

# 79000789 — Fremont County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Neoclassical Revival brick courthouse (1909) on raised foundation, two stories crowned by low silver dome; outset central bay dominates facade with two-story Ionic columns in antis, pedimented entry and banded brick design; denticulated cornice supports parapet with centred balustrade and stone cap; terra-cotta window sills, second-story windows taller; rectangular solid, flat roof apart from central dome; metal cornice, stone columns. Photo viewed: front from northeast, dome behind parapet, central portico, rusticated/banded first story.

## Match decision

Chosen 1947ff17 v4, score 64.7, dist 0.3 m, named 'Fremont County Courthouse', 850.8 m2 complex footprint 40.8x25.0 m. Historic block modelled at documented scale inset (31.4x24.7 m, centre offset from footprint vertex-mean toward the north facade); west/south appendages in the merged footprint demoted to a low wing, not overscaled. Rejected f99f3d55 'Fremont County Law Enforcement Complex' (25.6 m north, 1890 m2), a5a244c6 Annex and de054bcb North Annex (named neighbours east).
Anchor = footprint ring vertex-mean (-111.68451056666667, 43.96776461111111), never the NRHP point
(-111.68441690199995, 43.967680819000066). Match confidence: high (exact name; footprint merged with appendages).

## Model / stages / palette / heights

1. Massing: 31.4x24.7 m two-story brick block on raised basement, flat parapet roof, central drum + low silver dome, outset central portico bay north, low demoted west appendage.
2. Openings: regular flat-arch sash bays two floors north/east/west, pedimented central entry; rear openings sparse (unseen face not gridded).
3. Refinement: Ionic columns, entablature/pediment, dentil cornice band, parapet balustrade, banded rustication strips, entry steps.

Heights eave 9.6 m / total 14.6 m: Two stories on raised basement eave/parapet 9.6m, dome top 14.6m from photo proportion; Overture height 7.7m understates parapet+dome.
Wall [0.55, 0.32, 0.24, 1], roof [0.62, 0.64, 0.66, 1], accent [0.85, 0.82, 0.74, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. lathed low silver dome on drum with drum lights (not shallow cone), wider/deeper outset central bay, tall sash with taller second story, Ionic columns seated sill-to-entablature with triangular pediment, parapet/inset flat roof, demoted merged appendage; merged cap honest. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in the tranche-2 cache. Scores are massing/openings/features/materials/footprint-fit, each /5. Window triangulation/X outlines in wireframe checks were not counted as modelled mullions; pale window slabs without sash division were scored as openings simplification. Merged/fragmented/unsure-match footprints were capped honestly.

Scores: 3.5/3/3/3.5/3 = 3.20
Verdict: HELD
Largest discrepancy: Low silver dome is rendered as a shallow cone and the Ionic portico/windows are narrow and thin versus the tall sash and outset central bay in the photo; merged footprint is filled by a demoted appendage, capping footprint fit.
footprintProblem: merged

## Independent re-judge — stage-5 (final)

Method: rendered `rounds/stage-5.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination text/photos in cache-tranche2-0, with regression check against the stage-3 judge above. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; merged/fragmented/unsure-match footprints capped (severe inset/fragment <= 2.5).

Final scores: 4/3/3.5/4/3 = 3.50
Verdict: PASS
Largest discrepancy: Windows remain narrow slits versus the wide tall sash in the photo, and the centred balustrade/denticulated cornice are weak; merged footprint's demoted appendage box caps footprint fit at 3.
footprintProblem: merged
Regression: No regression vs stage-3: shallow cone replaced by a proper hemispheric silver dome on a drum, brick/portico/columns now legible; balustrade still missing.
