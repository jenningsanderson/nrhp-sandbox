---
nrhp_ref: 96000193
name: Goffstown Congregational Church
state: new-hampshire
county: hillsborough
city: Goffstown
address: 10 Main St.
gers_id: a8cf3227-fb01-44d9-8b40-e0e1dd8aebb1
overture_version: 1
status: finished
lon: -71.60043903
lat: 43.0194839
eave_height_m: 7.4
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000193.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000193.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000193
sculpt: sculpt.py
anchor:
  lon: -71.60043903
  lat: 43.0194839
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000fc06dca96fe651c02ea9da6e8282454020f4c70f70e651c02371ea5e828245401a4e999b6fe651c0541b9c887e824540bbbb29406fe651c0d348f02b7b824540c19206126fe651c07a45a6327b824540fe124c906ce651c044183f8d7b824540a59cd43c6ce651c06792fd987b8245408d9f21776ce651c0e31d3b037e824540b250c6536ae651c054ed89647e8245404683caae6ae651c04c04053983824540fc06dca96fe651c02ea9da6e82824540
  bbox:
  - -71.6005897
  - 43.0193839
  - -71.6002397
  - 43.0196296
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000193 — Goffstown Congregational Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate, no model).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed; text+photos)

Queen Anne clapboard church, L-plan, gablefront east to Main St, sanctuary E-W, offset square tower SE corner of gablefront: bracketed cornice, flared elongated pyramidal asphalt roof, gable wall dormers pointed arch, louvered belfry sawtooth trim, fishscale panel, double-door entrance gable hood; matching north entrance; centered 3-part leaded window semicircular arch; king-post truss gable; north elevation 5 bays double leaded windows stickwork fishscale; south similar; 1-story hip vestry south brick/granite foundation gabled entrance porch; slate roof, brick chimney rear slope.

## Match decision

confident: point-in-footprint, score 106.2, Overture name 'Congregational Church of Goffstown'. Chosen GERS `a8cf3227-fb01-44d9-8b40-e0e1dd8aebb1` v1, score 106.2,
dist 0.0 m, area 551.3 m², sources OpenStreetMap.
Anchor = footprint ring vertex-mean (-71.600439030, 43.019483900), never the NRHP
point (-71.60030413999993, 43.01960092000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roof/tower forms per nomination (u at 6°).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/dormers, porch/steps, parapets as documented; lettering not modelled.
4. Judge gate: 3/3/3/4/4 = 3.40, HELD. Largest discrepancy: tower spire short and squat; no pointed-arch gable wall dormers.
5. Fix round: spire elongated with flared skirt (12.6 to 19.0 m + finial; total_height_m updated) so tower dominates sanctuary roof; pointed-arch gable wall dormers on E/S/N spire faces; third south sanctuary window in the documented rhythm; fishscale frieze, stickwork uprights, sawtooth belfry brackets, king-post truss in east gable. Saved as `rounds/stage-5.gltf`; awaiting re-judge (JUDGE.md untouched).

Heights eave 7.4 m / total 19.0 m. Eave 7.4/total 19.0m elongated flared spire (stage 5, was 16.6m): sanctuary + tower photo proportion; no Overture height.
Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

## Judge reviews

# Judge review — 96000193 Goffstown Congregational Church
Judge agent: separate judge (0db914d1-74fc-45a4-a69a-e93bf23dbe0f)
Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Tower spire is short and squat; elongate the flared pyramidal roof and add its pointed-arch gable wall dormers.
footprintProblem: none
L-plan sanctuary, south hip-roof vestry and offset SE tower are present, but sanctuary roof mass dominates the tower.
Centred arched leaded window and north five-bay rhythm are good; south elevation has only two windows vs documented similar rhythm.
Belfry arches, bracketed cornice and door hood present; fishscale, stickwork, sawtooth trim and king-post truss are absent.
Point-in-footprint named church match; L-plan outline fits, so footprint is not the problem.

## Re-judge after stage 5
Re-judge scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Spire dormers and king-post truss are crude stepped approximations and vestry windows are generic; refine proportions without adding undocumented detail.
footprintProblem: none
Flared, elongated spire to 19.0 m with pointed-arch gable wall dormers now dominates the sanctuary roof, fixing the squat stage-3 silhouette.
Third south sanctuary window completes the documented rhythm; fishscale frieze, stickwork and sawtooth brackets added with no regression, improvement from prior mean 3.40.
