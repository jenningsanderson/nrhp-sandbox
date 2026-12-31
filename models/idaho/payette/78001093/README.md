---
nrhp_ref: '78001093'
name: Moss, A. B., Building
state: idaho
county: payette
city: Payette
address: 137 N. 8th St.
gers_id: ddb71276-6a17-42b4-88ef-78ab5f9e6a15
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.93549567142857
lat: 44.07644693333333
eave_height_m: 8.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001093.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001093.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001093
sculpt: sculpt.py
anchor:
  lon: -116.93549567142857
  lat: 44.07644693333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000160000006c6578a2da3b5dc01ba19fa9d7094640ab11b00ce03b5dc062670a9dd709464099d4d006e03b5dc0fa522e43d2094640c95b0938df3b5dc023d2db44d2094640765dae34df3b5dc0d79c28aecf094640c9e2a36ae03b5dc0849ecdaacf094640ab84dd66e03b5dc03e12e5c1cc0946400bdb0539de3b5dc0e50e9bc8cc094640ee7c3f35de3b5dc0041a1131ca094640fe0c6fd6e03b5dc0c85d8429ca094640e0aea8d2e03b5dc00554933bc70946404b4bf619e13b5dc07094bc3ac7094640c2ac0617e13b5dc05f5d15a8c5094640c442ad69de3b5dc0595826b2c5094640d0639467de3b5dc0782f5283c409464009c6c1a5e33b5dc0ef79596ec40946400fcbb09be33b5dc0929d6d24bf094640bef8a23dde3b5dc01b536639bf094640adf2a908dc3b5dc0b7932d37bd094640cb530c46db3b5dc086376bf0be09464072535e86da3b5dc0b0b618f2be0946406c6578a2da3b5dc01ba19fa9d7094640
  bbox:
  - -116.9357695
  - 44.0760869
  - -116.9352127
  - 44.076894
footprint_problem: too-big
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78001093 — Moss, A. B., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story brick commercial building (1895) distinguished by two large brick 'chevrons' breaking the roofline as false fronts for twin facade units, emerging from banded brick ornamentation flanked by abbreviated piers terminating in brick finials; windows with cut-stone sills and brick segmental arches with stone keystones united by brick banding; first-story facade recessed centre doorway with black-bordered plate glass. Photo viewed front from northeast: east facade with twin chevron parapets and segmental-arch second-story windows, long north side wall with five segmental windows and painted sign, plate-glass storefront.

## Match decision

Chosen ddb71276 v2, score 90, point-in-footprint, but 2500.1 m2 merged downtown block (44.5x89.2 m). Historic building modelled at documented two-story scale inset in the north-east portion of the footprint (26.4x18.2 m, centre offset (+8.9,+40.35 m) from vertex-mean, containing the NRHP point); remainder of merged polygon not modelled. Rejected 047f2a6b (544.6 m2, 24.2 m west — neighbour) and 8bd4b1c2 (2497.9 m2 merged east).
Anchor = footprint ring vertex-mean (-116.93549567142857, 44.07644693333333), never the NRHP point
(-116.93530312899998, 44.076787711000065). Match confidence: medium (merged GERS; inset at point/north-east block).

## Model / stages / palette / heights

1. Massing: 26.4x18.2 m two-story brick block inset in merged footprint, flat roof behind parapet, twin chevron false fronts on east facade.
2. Openings: east segmental-arch second-story windows in twin units, recessed centre door + plate glass ground, north side five segmental windows; unseen south/west sparse.
3. Refinement: chevron parapet prisms, pier finials, brick banding strips, stone sill band.

Heights eave 8.2 m / total 10.6 m: Two-story commercial eave 8.2m/chevron top 10.6m from photo; Overture height 4.64m is merged average.
Wall [0.56, 0.32, 0.24, 1], roof [0.34, 0.31, 0.28, 1], accent [0.86, 0.82, 0.74, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. twin chevron false fronts enlarged as elevation triangles with trim coping and banded ornament below, pier finials, larger segmental-arch windows and plate-glass shopfronts, parapet/inset flat roof; merged cap honest. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (independent-judge HELD)

Twin chevrons rebuilt as 3D extruded ornate brick false fronts: nested trim/wall/roof triangles, centre disc, dentil course and apex finials, seated on the east facade; west rear and north ground openings added. Merged downtown footprint cap unchanged. Plain sash materials, openings seated/proud, no floating geometry. `sculpt.py` no-args writes candidate = `rounds/stage-6.gltf`, verified run. Footprint/anchor/FOOTPRINTS unchanged; no new judge scores claimed.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in the tranche-2 cache. Scores are massing/openings/features/materials/footprint-fit, each /5. Window triangulation/X outlines in wireframe checks were not counted as modelled mullions; pale window slabs without sash division were scored as openings simplification. Merged/fragmented/unsure-match footprints were capped honestly.

Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Twin brick chevron false fronts are underscaled/plain versus the large ornate chevrons in the photo, and the building is inset in a 2,500 m2 merged downtown polygon.
footprintProblem: merged

## Independent re-judge — stage-5 (final)

Method: rendered `rounds/stage-5.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination text/photos in cache-tranche2-0, with regression check against the stage-3 judge above. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; merged/fragmented/unsure-match footprints capped (severe inset/fragment <= 2.5).

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Twin chevrons read as plain pediments versus the large ornate brick chevrons in the photo, and the building is inset in a ~2,500 m2 merged downtown polygon, capping footprint fit.
footprintProblem: merged
Regression: No regression vs stage-3: chevrons/finials enlarged, plate-glass storefront and segmental-arch upper windows now legible.

## Independent re-judge — stage-6 (final)

Method: rendered `rounds/stage-6.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination text/photos in cache-tranche2-0, with regression check against the stage-5 judge above. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; merged/fragmented/unsure-match footprints capped (severe inset/fragment <= 2.5).

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Twin chevrons are now ornate nested false fronts with finials but still read as triangular pediments versus the large shaped brick chevrons in the photo, and the building is inset in a ~2,500 m2 merged downtown polygon, capping footprint fit.
footprintProblem: merged
Regression: No regression vs stage-5: chevron ornament, plate-glass storefront, segmental-arch upper windows and rear openings improved; footprint cap unchanged.
