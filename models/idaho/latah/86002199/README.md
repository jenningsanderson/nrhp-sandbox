---
nrhp_ref: '86002199'
name: Boarding House
state: idaho
county: latah
city: Potlatch
address: 850 Pine St.
gers_id: 11174355-61ba-4ace-81d9-d206eef1f463
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.90089970714287
lat: 46.924294478571426
eave_height_m: 6.2
total_height_m: 10.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002199.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002199.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002199
sculpt: sculpt.py
anchor:
  lon: -116.90089970714287
  lat: 46.924294478571426
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000dafe9595a6395dc03944dc9c4a7647402f90fbb1a4395dc0d408a2934a7647409ab91b9fa4395dc0adb882b75176474003610212a8395dc0e26f20c9517647406ea12b11a8395dc053115d0652764740265fbf16aa395dc04d0c6e1052764740795d1a1aaa395dc000755ebe50764740c60ecfb7aa395dc05473b9c150764740e46c95bbaa395dc00db386414f7647404af08634aa395dc04f74023f4f7647409deee137aa395dc0f0cd250b4e764740a441c010a8395dc061133e004e7647407ac2120fa8395dc08a4a34924e76474016a4198ba6395dc04f8ea78a4e764740dafe9595a6395dc03944dc9c4a764740
  bbox:
  - -116.9010457
  - 46.9241509
  - -116.9006727
  - 46.9243794
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002199 — Boarding House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Two-story nearly L-shaped shiplap boarding house, gable overhang roof exposed rafters, pyramidal cupola on wood shake roof, concrete foundation, faces north with three north doors, two east doors, west basement door; centered recessed open-post north porch two posts/balustrade with overhang even with wings, east open-post porch four posts off-center north, southeast stoop; double-hung two-over-two windows counted north 9 main/10 upper, south 5/4, west 6/10, east 7/7 (modelled at documented rhythm on visible faces, not invented grids on unseen faces beyond counts); west shed porch enclosed, metal porch roofs. Photo view from north: two gable wings, center porch, chimney.

## Match decision

Nearest footprint 28.4x25.3m L-outline 1.9m from point at 850 Pine; outline merges wings/porches/garage area so wrong-shape in detail, massing follows its L. Chosen 11174355-61ba-4ace-81d9-d206eef1f463 v4 score 38.1, dist 1.9 m,
area 433.4 m2. Anchor = footprint ring vertex-mean (-116.90089970714287, 46.924294478571426),
never the NRHP point (-116.90064937099999, 46.92429900800005).
footprintProblem: wrong-shape

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 degrees).
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash, dark glazing).
3. Refinement: bands, chimneys, porch/balcony/steps, dormers/cupolas as documented;
   lettering not modelled.

Heights eave 6.2 m / total 10.75 m from nomination form, documented dimensions
and photo proportion. Wall [0.6, 0.65, 0.58, 1], roof [0.36, 0.33, 0.3, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard.
Gaps: heights and some bay positions from photo proportion where text is silent;
unseen faces kept plain or at documented counts only.
Mapillary not used — NPS text/photos were sufficient.

## Stage-5 fix (2026-12-31, judge HELD)

Pyramidal cupola with louvered faces seated on the roof junction, north and east open-post porches with posts/rails/doors, light shiplap walls, documented two-over-two rhythm on all faces both floors. Common lessons applied: panelized large wall/roof quads, openings offset proud of the wall plane with outward computed from the modelled block (not the merged-footprint centroid), white baseColorFactor so the textured wall colour renders as specified, plain sash with dark glazing, documented heights, no floating elements; flat roofs are plain roof material behind parapets, never wall texture. Palette wall [0.88, 0.87, 0.8, 1], roof [0.4, 0.36, 0.32, 1], accent [0.10, 0.14, 0.18, 1], texture clapboard; eave 6.2 m / total 10.75 m. `rounds/stage-5.gltf` = `candidate.gltf` (byte-identical), built by the clean final `sculpt.py` (FOOTPRINTS ring-mean anchor unchanged). Regression check: four-azimuth render inspected against stage-3 and the nomination photos; documented massing/bay rhythm retained except where the judge's largest discrepancy required the change above. Awaiting independent re-judge; no new scores claimed.

## Judge reviews

# Independent judge — stage-3 — 86002199 Boarding House

Method: independent judge (not sculptor); rendered `rounds/stage-3.gltf` in 4 azimuths (45/135/225/315), z-buffered and texture-aware, and compared against nomination Section 7 text and Photos sheets in cache-tranche2-20 plus the README match/evidence record. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; footprint fit capped below 3 where footprintProblem is too-big/too-small/unsure/wrong-shape/wrong-building (one-of-several treated as unsure).

## Scores
- massing/roof: 3
- openings/bays: 3
- features: 2
- materials/color: 2
- footprint fit: 2.5
- mean: 2.50

## Verdict
HELD

## Largest discrepancy
Pyramidal cupola missing (flat roof cap), north/east open-post porches absent, green-grey walls vs light shiplap, roofs oversized.

## footprintProblem
wrong-shape

Two gable wings in L arrangement and regular two-over-two rhythm present.

## Independent re-judge (stage-5 candidate)

Light shiplap and two-over-two rhythm on all faces landed, fixing blank/green-grey walls, but cupola/porch features are weak and wrong-shape cap stands.

Final scores: 3/4/2/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Pyramidal cupola is tiny and north/east porches read as small flat slabs; L outline merges wings/porches/garage area
footprintProblem: wrong-shape
