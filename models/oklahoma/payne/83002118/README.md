---
nrhp_ref: '83002118'
name: Hoke Building
state: oklahoma
county: payne
city: Stillwater
address: 121 W. 7th Ave.
gers_id: f5f81ad8-d430-4ab6-beef-3f22342cdb03
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held reassigned by documented 40x90ft
  dimensions
lon: -97.05953686
lat: 36.11426652
eave_height_m: 11.4
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002118.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002118.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002118
sculpt: sculpt.py
anchor:
  lon: -97.05953686
  lat: 36.11426652
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000733678bace4358c08c97b89f9d0e4240cc22b9a1ce4358c094b1906fa50e4240bf6ec78ad04358c0b1266085a50e4240bf85d09cd04358c0516b9a779c0e42405bf4a9bece4358c09e36f4609c0e4240733678bace4358c08c97b89f9d0e4240
  bbox:
  - -97.0596077
  - 36.1141473
  - -97.0594868
  - 36.1144263
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held reassigned by documented 40x90ft
    dimensions
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002118 — Hoke Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge; identity_held reassigned by documented 40x90ft dimensions. No judge scores claimed; awaiting independent judge.

## Evidence

Hoke Building three-story red paver brick, originally two stories 40x90ft with 1922 addition/third floor, only multi-story office structure in Stillwater, glazed storefront ground floor, paired/triple sash windows upper floors, stone bands. Text read, photo viewed (right, taller block).

## Match decision

Chosen GERS `f5f81ad8-d430-4ab6-beef-3f22342cdb03` v1, score 36.9, dist 3.1 m,
area 317.0 m², sources ['OpenStreetMap']. point-in footprint is 5m-wide Selph lot; reassigned 317.0m2 11x31m = 40x90ft Hoke dimensions, adjacent-lot shift - identity_held reassignment.
Anchor = footprint ring vertex-mean (-97.05953686, 36.11426652), never the NRHP point
(-97.05963975699996, 36.11431337200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 31.2×11.9 m block on footprint axes
   (u at 92.0°, front at +v bearing 180°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 11.4 m / total 12.3 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band. Addresses judge's largest discrepancy ("identity/footprint held: reassigned by documented 40x90ft dimensions") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002118 Hoke Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/2.5/3.5/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity/footprint held: reassigned by documented 40x90ft dimensions
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Hoke Building three-story red paver brick, originally two stories 40x90ft with 1922 addition/third floor, only multi-story office structure in Stillwater, glazed storefront ground floor, paired/triple sash windows upper floors, stone bands. Text read, photo viewed (right, taller block). Model: 1. Massing: footprint-rooted 31.2×11.9 m block on footprint axes (u at 92.0°, front at +v bearing 180°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled. Match: score 36.9, dist 3.1 m, area 317.0 m², sources ['OpenStreetMap']. point-in footprint is 5m-wide Selph lot; reassigned 317.0m2 11x31m = 40x90ft Hoke dimensions, adjacent-lot shift - identity_held reassignment. Anchor = footprint ring vertex-mean (-97.05953686, 36.11426652), never the NRHP point (-97. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (3 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/2.5/4/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: reassigned by documented 40x90ft dimensions
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: Hoke Building three-story red paver brick, originally two stories 40x90ft with 1922 addition/third floor, only multi-story office structure in Stillwater, glazed storefront ground floor, paired/triple sash windows upper floors, stone bands. Text read, photo viewed (right, taller block). Hoke Building three-story red Stage-5 fix components: storefront (evidence-supported: storefront; unsupported/generic: none); triangles 780->822, bbox [13.6, 12.3, 32.1]->[13.6, 12.3, 32.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
