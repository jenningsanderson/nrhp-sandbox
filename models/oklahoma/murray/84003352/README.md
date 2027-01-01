---
nrhp_ref: '84003352'
name: Murray County Courthouse
state: oklahoma
county: murray
city: Sulphur
address: Wyandotte Ave.
gers_id: 346c55f9-6530-4fad-a4a6-1f5b1593617f
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held (score 27.1, nearest 12.9m)
lon: -96.97510108
lat: 34.50471474
eave_height_m: 8.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003352.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003352.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003352
sculpt: sculpt.py
anchor:
  lon: -96.97510108
  lat: 34.50471474
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000078a0a932673e58c06f8445459c404140dca4fd6a693e58c06951442b9c40414047ce1d58693e58c07dfcefd297404140196a5e1f673e58c017efc7ed9740414078a0a932673e58c06f8445459c404140
  bbox:
  - -96.9751842
  - 34.5046333
  - -96.9750441
  - 34.504769
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held (score 27.1, nearest 12.9m)
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003352 — Murray County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo viewed (front, 1983): 1923 two-story red/tan polychrome brick Neoclassical Revival, flat roof, front (north/Wyandotte) four concrete Tuscan columns, slightly recessed central section, brick arches over central doorway + ground windows, patterned keystone/parquet brick in entry arch, concrete frieze inscribed MURRAY COUNTY COURT HOUSE, projecting cornice + balustraded parapet with four concrete torches above columns, two concrete urns in niches flanking door.

## Match decision

Chosen GERS `346c55f9-6530-4fad-a4a6-1f5b1593617f` v4, score 27.1, dist 12.9 m,
area 182.3 m², sources Microsoft ML Buildings. nearest candidate score 27.1 dist 12.9m, margin 9.5; 12.4x14.7m fits small 2-story courthouse photo proportions; S/W neighbours rejected as separate square buildings; identity_held (below 34, road match not in match evidence).
Anchor = footprint ring vertex-mean (-96.97510108, 34.50471474), never the NRHP point
(-96.97490726299998, 34.50474786500007).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u -7.6..5.2 m, v -9.0..6.0 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): thicker Tuscan columns with capitals, entablature + inscription panel, torches seated on parapet pedestals with flames, arched urn niches. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 8.0 m / total 9.2 m from nomination form and photo
proportion. Palette WALL [0.55, 0.3, 0.24, 1] / ROOF [0.38, 0.36, 0.34, 1] / ACCENT [0.85, 0.82, 0.74, 1],
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 84003352 Murray County Courthouse
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok2-2 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/2.5/2.5/3/2.5 = 2.70
Verdict: HELD
Largest discrepancy: identity_held score 27.1; four Tuscan columns, inscribed frieze, balustraded parapet/torches and urn niches barely read, torches float at roof edge.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story polychrome brick Neoclassical block, flat roof, arched entry/windows at photo proportions. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: torches present but placement weak; lettering absent; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: identity_held unchanged; Tuscan columns/frieze/torches seated/urn niches now present.
footprintProblem: none
