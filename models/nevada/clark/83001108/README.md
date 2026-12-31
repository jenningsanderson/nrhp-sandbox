---
nrhp_ref: 83001108
name: U.S. Post Office and Courthouse
state: nevada
county: clark
city: Las Vegas
address: 300 E. Stewart Ave.
gers_id: 4e290206-f322-4cc9-9d3c-b62de4db0fe8
overture_version: 3
status: finished
held_reason: null
lon: -115.14123767777778
lat: 36.17282566666667
eave_height_m: 13.0
total_height_m: 14.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001108.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001108.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001108
anchor:
  lon: -115.14123767777778
  lat: 36.17282566666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a000000112917740cc95cc07c8c03f9231642402e39ee940ec95cc0bb325ea91d16424090cc34ab08c95cc03b0ac67718164240c7bab88d06c95cc0384e0af31e164240085ff30508c95cc025afce3120164240de0d582808c95cc07ee02a4f2016424031653b3a09c95cc04402fc091d1642400034efdd0bc95cc09de568441f16424000db66cf0ac95cc071885d8022164240112917740cc95cc07c8c03f923164240
  bbox:
  - -115.141515
  - 36.1726217
  - -115.141025
  - 36.1729728
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 808a2be1-2c0c-4130-9719-e91c2f1bf4d4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001108 — U.S. Post Office and Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge (HELD retained).

## Evidence

U.S. Post Office and Courthouse / Federal Building (1933, now Mob Museum, 300 E Stewart Ave). NPS Text Section 7 + Photo 1 (south facade) viewed: great three-story block 119'10 x 76'0, neoclassical, raised foundation, brick walls, terra-cotta first floor/trim, central colonnade of eight massive flat-sided fluted Ionic columns flanked by massive end bays, side colonnades six columns, colonnades in 2nd/3rd floors, six-bay arcade first floor front, entablature + Georgian balustraded parapet, wide granite stair. Lettering not modelled.

## Match decision

ACCEPT top: score 90.0, point-in-footprint, named The Mob Museum, 697.1 m2, margin 50.9. Footprint is L/notched (underground speakeasy candidate adjacent); modelled documented 36.5x23.2 m block inside it.
Anchor = footprint ring vertex-mean (-115.14123767777778, 36.17282566666667),
never the NRHP point [-115.14128505099995, 36.17279315600007]. Footprint 697.1 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'The Mob Museum'. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted;
78003379 grouped under 72000764).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 13.0 m, total 14.6 m. Eave/entablature 13.0 m, parapet 14.6 m (three tall stories + raised basement); Overture height 21.98 m rejected as merged/ML outlier.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. Mapillary panorama search used only
where NPS PDFs were not digitized (no coverage found; see Evidence).

Stage 5 fix round (independent re-judge pending; HELD verdict and footprint flags unchanged, no new scores claimed): flat roof confirmed as entablature + balustraded parapet (balustrade rails on front and both sides, no hip/pyramid roof), eight front Ionic columns with capitals/bases and architrave, six-column side colonnades with capitals, terra-cotta arcade piers between the six bays with a central entry door, and wide granite stair cheek walls. Regression vs stage 3: existing massing/footprint/anchor unchanged except as stated above; openings remain regular rectangles/arches in even bays with no overlapping or irregular shapes introduced, and silhouette details were checked against the nomination text/photos (or substitute source where so labelled) -- no statue/spire, disc-cap, or unevidenced-complexity regressions. Stage-5 candidate saved as `rounds/stage-5.gltf` (= `candidate.gltf`); package rebuilt and verified.

## Judge reviews

# Judge review — 83001108 U.S. Post Office and Courthouse

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-3 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/3/3/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: Roof reads as pyramid/hip instead of flat entablature with balustraded parapet; eight-column front colonnade, six-bay arcade and granite stair weak in render.
footprintProblem: none

## Assessment
Three-story neoclassical brick/terra-cotta block, colonnade intent and named 697 m2 footprint; documented 36.5x23.2 m inside L outline.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Flatten roof to parapet/balustrade, build 8+6 column colonnades, first-floor arcade and wide stair.

## Stage-5 fix (sculptor; independent re-judge pending)

Fix applied to the largest discrepancy above: flat roof confirmed as entablature + balustraded parapet (balustrade rails on front and both sides, no hip/pyramid roof), eight front Ionic columns with capitals/bases and architrave, six-column side colonnades with capitals, terra-cotta arcade piers between the six bays with a central entry door, and wide granite stair cheek walls.

Regression/detail check vs stage 3 (sculptor self-check, not a re-judge): massing, footprint, GERS and anchor unchanged except as stated; window/opening regularity preserved (regular rectangles/arches, even bay rhythm, no overlapping bays); silhouette checked against Section 7/photos or the labelled substitute source. Verdict remains HELD with the stage-3 scores above until an independent re-judge scores `rounds/stage-5.gltf`.

## Re-Judge (stage 5, independent)

Independent re-judge (did not sculpt, judge stage 3, or fix this model).
Scored `rounds/stage-5.gltf` (= `candidate.gltf`, verified identical)
rendered with `pipeline/render_gltf_png.py` against README evidence and
nomination Section 7/photos in cache-tranche2-3 (text-only/substitute
where so labelled; placeholder PDFs there). Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Re-Judge scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: Front eight-column arcade/granite stair remain weak from the render viewpoint and flat roof plane triangulates, though entablature/balustraded parapet now read.
footprintProblem: none

Assessment: Pyramid/hip misread fixed; side colonnades with capitals, terra-cotta piers and parapet present; openings regular.
Regression/detail check vs stage 3: window/opening regularity and bay
rhythm checked in render (regular rectangles/arches, no new overlapping
or irregular bays); silhouette details (tower/spire, parapet, porch,
chimney, cupola) checked against Section 7/photos or labelled substitute
source; no statue/spire, disc-cap or unevidenced-complexity regression
beyond the largest discrepancy above.
