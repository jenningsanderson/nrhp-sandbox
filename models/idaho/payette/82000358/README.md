---
nrhp_ref: '82000358'
name: Jacobsen, N. A., Building
state: idaho
county: payette
city: Payette
address: N. 8th St. and 1st Ave.
gers_id: e3936eef-bfab-4727-9012-4098273777ae
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.93622524999999
lat: 44.0734565
eave_height_m: 8.3
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000358.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000358.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000358
sculpt: sculpt.py
anchor:
  lon: -116.93622524999999
  lat: 44.0734565
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000fad4b14ae93b5dc0caa99d616a0946406fb72407ec3b5dc029b2d6506a09464087f9f202ec3b5dc012bef737680946406f9d7fbbec3b5dc012bef73768094640e6e786a6ec3b5dc00a14b1886109464076c24b70ea3b5dc0da8f14916109464017ba1281ea3b5dc08fdfdbf46709464029594e42e93b5dc0605b3ffd67094640fad4b14ae93b5dc0caa99d616a094640
  bbox:
  - -116.936324
  - 44.073289
  - -116.936112
  - 44.073559
footprint_problem: unsure-match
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

# 82000358 — Jacobsen, N. A., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story brick structure, thirty-foot frontage on North Eighth Street and seventy-nine-foot frontage on First Avenue, one large store space first story and offices second; second-story pilasters rise through corbel table of outset bricks to slightly above parapeted roofline dividing bays — two bays facing North Eighth each single large window with segmented lower sash, five bays facing First Avenue each pair of such windows; corner turret band of tall narrow double-hung sash at second-story level, attic band of small square sashes near roofline; original crenellated turret cap removed early, absent in 1910s photo; plate-glass storefronts with inset entry, woodwork surviving; stone plaque below denticulated sill course. Photo viewed from west-northwest: chamfered corner turret, long west facade, north facade right, parapet pilasters.

## Match decision

Chosen e3936eef v2, score 36.8, dist 3.2 m, 344.9 m2 L-shaped footprint whose chamfered northwest corner matches the documented corner turret, west wing 10.8x29.8 m along 8th St. and north-east wing along 1st Ave. Rejected 152c4a87 (score 31.8, 8.2 m east, no turret chamfer — neighbouring block) and ba39d539 (2355 m2 merged). Margin is small; confidence medium.
Anchor = footprint ring vertex-mean (-116.93622524999999, 44.0734565), never the NRHP point
(-116.93611847899996, 44.073456873000055). Match confidence: medium (top score + turret chamfer form).

## Model / stages / palette / heights

1. Massing: L plan — west wing 10.8x29.8 m + north-east wing, two stories, flat parapet roof, chamfered NW corner turret rising above parapet (cap removed, no crenellation invented beyond low cap).
2. Openings: west five paired segmented sash bays + storefront arches, north two large windows + storefront, turret tall narrow sash + attic square sashes.
3. Refinement: pilasters through corbel table, denticulated sill band, cornice band, plaque box (no lettering).

Heights eave 8.3 m / total 10.4 m: Two-story commercial eave 8.3m/turret 10.4m from photo; Overture height 5.65m fragmentary.
Wall [0.56, 0.32, 0.24, 1], roof [0.34, 0.31, 0.28, 1], accent [0.86, 0.82, 0.74, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. chamfered corner turret with tall narrow sash, attic square sash and low cap (crenellation removed), pilasters through corbel table above parapet, plate-glass shopfronts, L-plan inset roofs with no slab over notch, plaque panel; unsure-match cap honest. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (independent-judge HELD)

Prominent round corner turret via s.cyl (pale drum proud of NW corner, corbelled base, cap ring, low cone cap and finial) with tall sash band and attic square sashes on W/NW/N tangent faces; pale upper storey panels on west/north faces behind proud windows/pilasters; rear/east/south openings added. Unsure-match cap unchanged. Plain sash materials, openings seated/proud, no floating geometry. `sculpt.py` no-args writes candidate = `rounds/stage-6.gltf`, verified run. Footprint/anchor/FOOTPRINTS unchanged; no new judge scores claimed.

## Judge reviews

# Independent judge — stage-3

Method: rendered `rounds/stage-3.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination Section 7 text and photos in the tranche-2 cache. Scores are massing/openings/features/materials/footprint-fit, each /5. Window triangulation/X outlines in wireframe checks were not counted as modelled mullions; pale window slabs without sash division were scored as openings simplification. Merged/fragmented/unsure-match footprints were capped honestly.

Scores: 3/2.5/2.5/3.5/3 = 2.90
Verdict: HELD
Largest discrepancy: Corner turret is essentially absent under an overscaled slab-roof overhang and plate-glass storefronts are rendered as arched pale openings; match margin over the neighbouring block is small, capping fit.
footprintProblem: unsure-match

## Independent re-judge — stage-5 (final)

Method: rendered `rounds/stage-5.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination text/photos in cache-tranche2-0, with regression check against the stage-3 judge above. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; merged/fragmented/unsure-match footprints capped (severe inset/fragment <= 2.5).

Final scores: 3/3/2.5/3/3 = 2.90
Verdict: HELD
Largest discrepancy: Signature chamfered corner turret with its tall narrow sash band and attic square sashes is essentially absent (flat square roof cap only), and brick is uniformly red versus the pale upper storey; small match margin caps footprint fit.
footprintProblem: unsure-match
Regression: No regression vs stage-3: plate-glass storefronts and paired upper windows improved and overscaled roof overhang removed; turret still missing.

## Independent re-judge — stage-6 (final)

Method: rendered `rounds/stage-6.gltf` at four rotations (azimuth 45/135/225/315, z-buffered) and compared with nomination text/photos in cache-tranche2-0, with regression check against the stage-5 judge above. Scores are massing/openings/features/materials/footprint-fit, each /5. PASS requires mean >= 3.5, no score < 3, and footprint-fit >= 3; merged/fragmented/unsure-match footprints capped (severe inset/fragment <= 2.5).

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: Round corner turret with tall sash band, attic square sashes and pale upper panels is now prominent, but it reads as a proud pale silo with flat disc cap versus the photo's chamfered corner bay; small match margin caps footprint fit at 3.
footprintProblem: unsure-match
Regression: No regression vs stage-5: turret, pale upper storey, paired upper windows and plate-glass storefronts all improved; turret geometry remains over-round/proud.
