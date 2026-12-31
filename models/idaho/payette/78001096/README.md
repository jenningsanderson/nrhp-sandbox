---
nrhp_ref: '78001096'
name: Woodward Building
state: idaho
county: payette
city: Payette
address: 23 8th St.
gers_id: 0daae745-82af-47f2-a337-c047266fc8dd
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.934589175
lat: 44.07428263333333
eave_height_m: 8.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001096.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001096.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001096
sculpt: sculpt.py
anchor:
  lon: -116.934589175
  lat: 44.07428263333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000021b7baf7cb3b5dc02db70fd4840946401596d3f9cb3b5dc01a129c9f87094640046b4194d43b5dc061d80693870946409f2f078bd43b5dc03eb72b4f7b09464048dfa469d03b5dc0e5b3e1557b094640d17d946cd03b5dc0d7b1005c7f0946400281cea4cd3b5dc0bf6f32607f094640f65fe7a6cd3b5dc02f4db62682094640e8bcc62ed13b5dc01d10d720820946407d7c9d2fd13b5dc05237065383094640ac2bb011d23b5dc028b858518309464041eb8612d23b5dc0c87bd5ca8409464021b7baf7cb3b5dc02db70fd484094640
  bbox:
  - -116.9348498
  - 44.0740756
  - -116.9343242
  - 44.0744514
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

# 78001096 — Woodward Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story 30x90 ft (9.1x27.4 m) brick commercial building distinguished by classically inspired iron cornices and white pressed-brick facade; cavetto between first and second stories supported by modillions at each end, cornice with four modillions; rusticated sandstone frames plate-glass first story, second-story windows framed by corbelled brick; second story unaltered apart from window air conditioner, first story modified. Photo viewed front from northwest: pale pressed-brick east facade, two large second-story windows, ornate cornice/modillions, plate-glass storefront with canopy.

## Match decision

Chosen 0daae745 v2, score 90, point-in-footprint, but 1112.7 m2 merged block 42x41.5 m. Documented 30x90 ft building modelled at exact scale inset in the north strip of the footprint (27.4 m E-W depth x 9.3 m N-S width, centre offset (+7.5,+13.85 m) from vertex-mean, east facade to 8th St.); remainder of merged polygon not modelled, footprint_problem merged. Rejected d3132d39 (548.8 m2 merged south) and ff42223e (106.9 m2 east neighbour).
Anchor = footprint ring vertex-mean (-116.934589175, 44.07428263333333), never the NRHP point
(-116.934556526, 44.07426630300006). Match confidence: medium (merged GERS; exact documented dims fit north strip).

## Model / stages / palette / heights

1. Massing: 27.4x9.3 m two-story block inset in merged footprint, flat roof behind parapet/cornice, east facade.
2. Openings: two large second-story east windows, plate-glass storefront + entry east, sparse north side windows (party-wall south not gridded).
3. Refinement: iron cornice + cavetto bands, modillion boxes, rusticated storefront piers, canopy.

Heights eave 8.4 m / total 9.8 m: Two-story commercial eave 8.4m/cornice top 9.8m from photo; Overture height 5.27m is merged average.
Wall [0.78, 0.7, 0.6, 1], roof [0.34, 0.31, 0.28, 1], accent [0.45, 0.36, 0.3, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. large wide second-story shop-sash windows, ornate dark iron cornice/cavetto bands with modillions, rusticated storefront piers, plate glass and seated canopy, parapet/inset roof; merged cap honest. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (independent-judge HELD)

White pressed-brick front only (trim panel behind proud windows/piers, name-frieze band without lettering; brick sides/rear); ornate iron cornice with dentils/modillions and stepped cavetto now on the front elevation only, no wrap; rear/south windows added. Merged footprint cap unchanged. Plain sash materials, openings seated/proud, no floating geometry. `sculpt.py` no-args writes candidate = `rounds/stage-6.gltf`, verified run. Footprint/anchor/FOOTPRINTS unchanged; no new judge scores claimed.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in the tranche-2 cache. Scores are massing/openings/features/materials/footprint-fit, each /5. Window triangulation/X outlines in wireframe checks were not counted as modelled mullions; pale window slabs without sash division were scored as openings simplification. Merged/fragmented/unsure-match footprints were capped honestly.

Scores: 3.5/3/3/4/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Two second-story facade windows are narrow/tall versus the large wide windows and ornate iron cornice/modillions in the photo; documented 30x90 ft block is inset in a merged polygon, capping fit.
footprintProblem: merged

## Independent re-judge — stage-5 (final)

Method: rendered `rounds/stage-5.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination text/photos in cache-tranche2-0, with regression check against the stage-3 judge above. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; merged/fragmented/unsure-match footprints capped (severe inset/fragment <= 2.5).

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Documented 30x90 ft block is inset in a merged polygon, capping footprint fit; facade is taupe rather than white pressed brick, the ornate iron cornice is simplified to modillion blocks, and the dark cavetto band wraps all elevations.
footprintProblem: merged
Regression: No regression vs stage-3: two second-storey facade windows now large/wide, plate-glass storefront, canopy and modillions legible.

## Independent re-judge — stage-6 (final)

Method: rendered `rounds/stage-6.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination text/photos in cache-tranche2-0, with regression check against the stage-5 judge above. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; merged/fragmented/unsure-match footprints capped (severe inset/fragment <= 2.5).

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Documented 30x90 ft block remains inset in a merged polygon, capping footprint fit; white pressed-brick front, front-only cornice/modillions and two wide upper windows now match the photo, but side/rear walls are plain taupe-brown slabs.
footprintProblem: merged
Regression: No regression vs stage-5: front-only white facade and cavetto/cornice fixed the all-elevation wrap, rear/south windows added; footprint cap unchanged.
