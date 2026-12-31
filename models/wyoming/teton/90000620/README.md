---
nrhp_ref: '90000620'
name: Jackson Lake Ranger Station
state: wyoming
county: Teton
city: Moose
address: Off Teton Park Rd.
gers_id: 7d21693b-7a33-4547-9635-1d517916d7ff
status: finished
held_reason: null
footprint_problem: one-of-several
lon: -110.5715848
lat: 43.87179765
eave_height_m: 3.3
total_height_m: 6.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000620.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000620.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000620
sculpt: sculpt.py
anchor:
  lon: -110.5715848
  lat: 43.87179765
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (wyoming-matches.json)
  footprint_version: 1
  footprint_wkb_hex: 0103000000010000000700000055e8723994a45bc0946cd0f297ef45402b6629fe94a45bc0e1a7bbfc98ef45403681d88896a45bc03698e19a96ef4540b41b221395a45bc0619390a394ef454079c1f1c693a45bc09bd31ba496ef454025a9f17794a45bc0b85c589297ef454055e8723994a45bc0946cd0f297ef4540
  bbox:
  - -110.5716879
  - 43.8717236
  - -110.5715196
  - 43.8718563
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: true
---

# 90000620 - Jackson Lake Ranger Station

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256 `18d00279a63d164f1619a15f66c4bd27e42299122e651ead44f18f46afb56de1`). Rendered with `pipeline/manual/render_fit.py` (`render.png`) from the nomination-photo viewpoint and visually compared. No generic generator, no photo textures, no Mapillary, never Overpass. NPS Text+Photos fetched cache-first sequentially with pauses (all 200, no 429) into the shared Wyoming NPS cache; Section 7 read, photos viewed. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence

Section 7: house/office with three associated outbuildings -- barn, garage, outhouse -- all USFS standard plans, novelty log siding painted brown, cedar shingle gabled roofs, concrete foundations; house and garage 1.5 storeys, barn 2.5, outhouse 1 (board-and-batten). Contributing resources 66, 76, 77 and the unnumbered outhouse (4). Photos JR-1 station front, JR-2 garage front (double X-braced doors), JR-3 barn side (X-braced door, small windows), JR-4 outhouse front -- all viewed. JR-1: main gable front with upper window and ground window, offset lower-gabled porch wing with posts, door, window and antler mount in the porch gable.

## Match decision / footprintProblem

Exact-name candidate `7d21693b-7a33-4547-9635-1d517916d7ff` 'Jackson Lake Ranger Station' v1 (OSM, 100.6 m2, 2 floors, 30.9 m from NRHP point); its L outline (11.0x9.8 m: main block + porch wing on the NW half) matches JR-1's massing, and it outranks the nearer 'Outbuilding' on identity despite that candidate's higher distance score. The two 'Jackson Lake Ranger Station Outbuilding' candidates (77.6 m2 at 15.3 m, 89.8 m2 at 58.6 m) are the barn/garage and the 3.8 m2 candidate the outhouse. Modelled building is the house only. footprintProblem: `one-of-several` (single allowed value). Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: main 1.5-storey gabled block + lower porch wing (recessed walls, posts, deck) following the L outline. 2 Openings/features: JR-1 front/porch openings, antler plaque, plain side/rear window rhythm. 3 Materials: novelty-log courses, corner boards, eave trim, chimney, porch rail. Render (NE front, matching JR-1) viewed: main gable, upper window, porch wing/door/posts read against the photo.

## Palette / heights

Brown novelty-log siding (clapboard texture), cedar-shingle roof, dark glazing, pale trim. Eave 3.3 m, main ridge 6.1 m, porch ridge 4.7 m, chimney 6.7 m -- 1.5-storey nomination + JR-1 proportion.

## Gaps / unmodelled complex members

Barn, garage and outhouse are contributing but unmodelled (footprints identified above for a later pass); side/rear elevations undocumented beyond JR-1, window rhythm inferred; antler mount abstracted as plaque; chimney placement inferred.

## Judge reviews

# Judge review — 90000620 Jackson Lake Ranger Station (stage 3)

Independent judge (did not sculpt this model). Render compared against
nomination photos JR-1..JR-4 and Section 7 in the shared Wyoming NPS
cache; README/sculpt.py read. Verified `candidate.gltf` ==
`rounds/stage-3.gltf`
(sha256 `18d00279a63d164f1619a15f66c4bd27e42299122e651ead44f18f46afb56de1`).

Scores: massing/roof 3.5, openings/bays 3.5, features 3.0,
materials/color 4.0, footprint fit 4.0 (mean 3.60)

Verdict: **PASS** (bar: mean ≥3.5, no category <3, footprint ≥3; ship
everything with quality noted either way). House only —
`footprint_problem: one-of-several` correctly flags the unmodelled
contributing barn, garage and outhouse.

Footprint: exact-name candidate `7d21693b-7a33-4547-9635-1d517916d7ff`
(100.6 m², L outline 11.0×9.8 m, 30.9 m from NRHP point) is the right
building despite the nearer "Outbuilding" candidate scoring higher on
distance; the L (main block + offset porch wing) matches JR-1, and the
two "Outbuilding" candidates plus the 3.8 m² candidate account for
barn/garage/outhouse. Anchor is the footprint ring vertex-mean,
unverified.

What reads well: 1.5-storey main gable with upper window and ground
window, offset lower-gabled porch wing with recessed door/window and
posts, brown novelty-log siding and cedar-shingle roofs per Section 7.

Largest fixes (next round, in order):
1. Model the contributing barn, garage and outhouse (footprints already
   identified) — three of four contributing resources are missing, the
   largest gap in the listing as shipped.
2. Antler mount in the porch gable is a blank pale plaque; JR-1 shows a
   distinct antler silhouette. Model a simple antler form or darken/
   shrink the plaque so it does not read as a vent. Porch rail and the
   rear chimney are not in evidence (JR-1 shows neither) — remove or
   justify them.
3. Side/rear window rhythm (four per side) is invented for undocumented
   elevations and the upper gable window is wider/more divided than
   JR-1's two-light window; simplify toward the photo and keep the
   inference flagged.
