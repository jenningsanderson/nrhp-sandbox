---
nrhp_ref: '100009607'
name: Abe Lincoln Trading Company
state: oklahoma
county: okfuskee
city: Clearview
address: North side of Main Street, 175 feet west of Clearview Road
gers_id: 13bcf2f7-c0e8-4aad-a4fc-21ff03f26d19
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.1871358
lat: 35.3971582
eave_height_m: 4.2
total_height_m: 4.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100009607.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100009607.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100009607
sculpt: sculpt.py
anchor:
  lon: -96.1871358
  lat: 35.3971582
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000800bb265f90b58c021787c7bd7b241407a008bfcfa0b58c021787c7bd7b241407a008bfcfa0b58c00bb8e7f9d3b24140800bb265f90b58c00bb8e7f9d3b24140800bb265f90b58c021787c7bd7b24140
  bbox:
  - -96.187194
  - 35.397094
  - -96.187097
  - 35.397201
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100009607 — Abe Lincoln Trading Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos PDFs NOT digitized (2K placeholders in cache). Substitute evidence: NPS Best Practices Review Jan 2024 + Oklahoma Historical Society release (searched 2026-12-31): ca.1903 local red sandstone, one-part commercial block, rectangular, unornamented stone walls, modest storefront with original fenestration, corrugated-metal shed-roof storefront canopy. No nomination photo viewed; fenestration count inferred from type, flagged.

## Match decision

Chosen GERS `13bcf2f7-c0e8-4aad-a4fc-21ff03f26d19` v4, score 54.6, dist 6.0 m,
area 104.1 m², sources Microsoft ML Buildings. score 54.6, dist 6.0m, polygon-overlap 0.69, margin 54.6; 8.8x11.8m rectangle north of Main St fits one-part block.
Anchor = footprint ring vertex-mean (-96.18713580, 35.39715820), never the NRHP point
(-96.18703033333331, 35.39719000000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u -5.3..3.5 m, v -7.1..4.7 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): storefront piers/bulkhead/transoms/sign band, corrugated canopy ribs, stone coursing; bay count remains inferred (nomination not digitized). Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 4.2 m / total 4.7 m from nomination form and photo
proportion. Palette WALL [0.62, 0.36, 0.28, 1] / ROOF [0.45, 0.42, 0.4, 1] / ACCENT [0.2, 0.18, 0.16, 1],
texture stone. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 100009607 Abe Lincoln Trading Company
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok2-2 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/2.5/2.5/3/3.5 = 2.90
Verdict: HELD
Largest discrepancy: nomination not digitized; storefront fenestration inferred from substitute sources, no photo to verify bay count.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): One-part red sandstone block, unornamented walls and corrugated shed canopy fit substitute evidence/footprint. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: canopy present; openings regular but unverified; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3/3/3/3.5 = 3.10
Verdict: HELD
Largest discrepancy: nomination not digitized, bay count inferred unchanged; storefront/canopy/coursing now present.
footprintProblem: none
