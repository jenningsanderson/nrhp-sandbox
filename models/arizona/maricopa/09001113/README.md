---
nrhp_ref: 09001113
name: Villa del Coronado
state: arizona
county: maricopa
city: Phoenix
address: 100-190 E. Coronado Rd.
gers_id: a4c4e336-b652-40f2-929e-765f4a0d0a05
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07032064
lat: 33.46897118
eave_height_m: 9.0
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09001113.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09001113.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09001113
sculpt: sculpt.py
anchor:
  lon: -112.07032064
  lat: 33.46897118
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d0000007cbcebc781045cc0ed4f98e60cbc4040409b66cb83045cc0d60dcaea0cbc4040631525d783045cc0801f1f3efabb40404f649c757c045cc0c7e58931fabb4040f649496a7c045cc01dd434de0cbc4040e390685d7e045cc070d28fe10cbc4040adf0d35d7e045cc077f123230cbc4040e90885ad7e045cc00cb1fa230cbc4040138832af7e045cc0ae861ff708bc4040957d57047f045cc0ae861ff708bc4040957d57047f045cc05bfe8d8708bc4040a7ff51407f045cc05bfe8d8708bc40409bde6a427f045cc0aa1d0fc704bc404066e2b1fa7e045cc0155e38c604bc404030421dfb7e045cc0ec54545804bc40407eb1529c7e045cc0ec54545804bc404072906b9e7e045cc02fc61bf400bc40402f675b7281045cc0ac4324f900bc40403b88427081045cc05dc87e7104bc40408e13701981045cc05dc87e7104bc4040c4b3041981045cc0fe1b6aca04bc4040ac2c1be780045cc0fe1b6aca04bc4040b84d02e580045cc0aefce88a08bc404071ccb22781045cc0aefce88a08bc404071ccb22781045cc0964451fb08bc404047c0328081045cc0964451fb08bc40401d41857e81045cc0892e03290cbc4040471c57c881045cc0892e03290cbc40407cbcebc781045cc0ed4f98e60cbc4040
  bbox:
  - -112.0705469
  - 33.4685728
  - -112.0700937
  - 33.4691442
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09001113 — Villa del Coronado

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage-4 was the judge gate).
Status held: stage-5 fix round addressing judge's largest discrepancy; awaiting independent re-judge.

## Evidence (Section 7 read; photos viewed where digitized)

Modern garden apartments, 14 apartment buildings + garages around two courtyards/pools; salmon-pink concrete block with mauve trim, red/buff brick inset rectangles/quoins, very low-pitched hipped light-gray asphalt roofs with deep projecting eaves and small louvered cupolas, long balconies/terraces with open metal railings, sliding glass doors wrapping corners, steel casements, brick entry enclosures with convex steel hoods, three-story U-shaped buildings 140/150 facing Coronado. Text read; photos in text.

## Match decision

Chosen GERS `a4c4e336-b652-40f2-929e-765f4a0d0a05` v1, score 38.7, dist 1.3 m,
area 2078.5 m², sources OpenStreetMap, USGS Lidar, margin vs best other candidate 2.9.
score38.7 dist1.3m area2078.5m2 U-shaped merged complex mass around courtyard (not single 483m2/floor building); modelled as south 3-story bar + 2-story legs within footprint. identity_held merged complex.
Anchor = footprint ring vertex-mean (-112.07032064, 33.46897118), never the NRHP point
(-112.07008239499999, 33.46858325300008).

## Model / stages / palette / heights

1. Massing: footprint-rooted ranges on footprint axes (u at 0°), every
   modelled range roofed; openings only on modelled wall planes.
2. Openings/features: bay rhythm, doors/windows and defining features per
   Section 7/photos above.
3. Refinement: parapets/bands/porches/balconies/chimneys as documented;
   accent material is dark glass only; flat roofs pale trim inset behind parapets.
5. Fix round (stage-5, regression-checked vs stage-3): brick inset rectangles on south piers, corner quoins, brick entry enclosures with stepped convex hoods (south and leg faces), inner-courtyard balconies, corner-wrapping sliding doors, deep eaves. Merged-complex identity cap unchanged.

Palette wall [0.88, 0.72, 0.68] / roof [0.72, 0.72, 0.7] / dark glass [0.08, 0.11, 0.15],
texture ashlar. Heights eave 9.0 m / total 11.6 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm. Mapillary not
used — NPS text/photos/figures were sufficient for this sculpt (or, where the
Photos PDF is a placeholder, text figures/description were used and labelled).

## Judge reviews

# Judge review — 09001113 Villa del Coronado (Maricopa County, Arizona tranche az8-1)

Independent judge (did not sculpt). Evidence: Section 7 read; Photos PDF placeholder, photos in text. Identity held: merged complex.
Renders: front and opposite views of candidate.gltf compared against Section 7/README palette; renderer ignores wall TEXTURE and painter shards on segmented caps/hips are renderer artifacts, not geometry, unless noted as a real defect above.

Scores: 3.5/3.5/3.0/3.0/2.5 = 3.10
Verdict: HELD
Largest discrepancy: Merged complex footprint modelled as one U mass (3-story south bar plus 2-story legs) rather than a single documented U building, with brick inset rectangles/quoins and brick entry enclosures with convex hoods absent
footprintProblem: merged

## Critique (massing/roof, openings/bays, features, materials/color, footprint fit)

U-shaped courtyard massing, very low-pitched hipped pale-gray roofs with deep eaves, three louvered cupolas, long balcony slabs/rails on south and outer leg elevations, and regular sliding-door openings match the garden-apartment description. Salmon-pink palette is right but ashlar TEXTURE is wrong for concrete block (renderer-ignored); inner-courtyard balconies and corner-wrapping sliding doors are absent.

## Regression + detail check

Regression/detail: cupolas and balconies are evidenced defining features and present; openings regular/on-plane. Painter shards on pale hip roofs are renderer artifacts. Merged identity caps footprint fit at 2.5. candidate.gltf == rounds/stage-3.gltf; sculpt.py build() is the full model.

## Re-judge (stage-5, separate agent, tranche az8-1)

Independent re-judge, separate from sculptor/judge/fixer. Candidate = stage-5 front + opposite renders (candidate.gltf hash equals rounds/stage-5.gltf) compared against Section 7/photos, README palette, and stage-3 front render for regression. Renderer ignores wall texture; painter shards on segmented caps/hips are renderer artifacts, not geometry.

Final scores: 3.5/3.5/3.5/3.0/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Merged complex footprint modelled as one U mass rather than a single documented U building; brick insets/quoins/hoods are present but barely legible at render scale
footprintProblem: merged

Critique + regression: Stage-5 additions present: brick inset rectangles on south piers, corner quoins, brick entry enclosures with stepped convex hoods, inner-courtyard balconies, corner-wrapping sliding doors and deep eaves. U courtyard massing, very low hipped pale-gray roofs, long balcony slabs/rails and regular sliding doors match the garden-apartment description; salmon-pink palette right but ashlar texture is wrong for concrete block (renderer-ignored), capping materials at 3.0. Regression: none vs stage 3 beyond evidenced detail; merged identity caps footprint at 2.5.
