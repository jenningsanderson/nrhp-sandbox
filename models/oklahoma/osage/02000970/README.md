---
nrhp_ref: 02000970
name: Marland Filling Station
state: oklahoma
county: osage
city: Hominy
address: 102 South Wood
gers_id: 72e3cff5-d5d9-4075-83d6-6bab30df7f10
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held size-convergence
  reassignment
lon: -96.39215542
lat: 36.4153608
eave_height_m: 3.6
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000970.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000970.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000970
sculpt: sculpt.py
anchor:
  lon: -96.39215542
  lat: 36.4153608
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000005dac298191958c079b6a2282b3542408e78b29b191958c0dff714a529354240d6a0794a181958c038fb5e9e293542404d028a47181958c0d2b9ec212b35424005dac298191958c079b6a2282b354240
  bbox:
  - -96.392188
  - 36.4153326
  - -96.3921069
  - 36.4153796
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held size-convergence
    reassignment
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000970 — Marland Filling Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: 1922 Marland triangular filling station, three equal 24ft sides, red brick running bond, low concrete-capped pediment centered on each facade, pent roof wrapping building ~2ft out with octagonal shingles, corbelled base, white concrete corner pilasters + belt course, MARLAND OILS sign board, each wall central entry flanked by two tall display windows with transoms.

## Match decision

Chosen GERS `72e3cff5-d5d9-4075-83d6-6bab30df7f10` v4, score 24.1, dist 15.9 m,
area 36.8 m², sources ['Microsoft ML Buildings']. REJECTED top two merged footprints 339.2/255.7m2 (score 35.8/34.6, margin 1.2); chose idx3 score 24.1 dist 15.9m area 36.8m2 extents 7.2x5.1m vs triangular 24ft sides (~23m2), size-convergence identity_held.
Anchor = footprint ring vertex-mean (-96.39215542, 36.41536080), never the NRHP point
(-96.39234328699996, 36.415262969000025). Identity: identity_held size-convergence reassignment.

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.3×6.3 m block on footprint axes
   (u at -0.7°, front at -v), roof form per evidence (triangle).
2. Openings/features: bay rhythm (0 front / 0 side bays,
   1 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.55, 0.32, 0.25, 1] ROOF [0.38, 0.28, 0.2, 1] ACCENT [0.88, 0.86, 0.8, 1] texture brick.
Heights eave 3.6 m / total 4.6 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: size-convergence reassignment") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 02000970 Marland Filling Station
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: identity/footprint held: size-convergence reassignment
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: 1922 Marland triangular filling station, three equal 24ft sides, red brick running bond, low concrete-capped pediment centered on each facade, pent roof wrapping building ~2ft out with octagonal shingles, corbelled base, white concrete corner pilasters + belt course, MARLAND OILS sign board, each wall central entry flanked by two tall display windows with transoms. Model: 1. Massing: footprint-rooted 7.3×6.3 m block on footprint axes (u at -0.7°, front at -v), roof form per evidence (triangle). 2. Openings/features: bay rhythm (0 front / 0 side bays, 1 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in scul Match: score 24.1, dist 15.9 m, area 36.8 m², sources ['Microsoft ML Buildings']. REJECTED top two merged footprints 339.2/255.7m2 (score 35.8/34.6, margin 1.2); chose idx3 score 24.1 dist 15.9m area 36.8m2 extents 7.2x5.1m vs triangular 24ft sides (~23m2), size-convergence identity_held. Anchor = footprin Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 0 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/2.5/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: identity/footprint held: size-convergence reassignment
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: stage-5 render still shows detached/offset or cluttered elements (see sheet check); no score raise credited for the fix, window regularity/silhouette otherwise as stage 3.
