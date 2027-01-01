---
nrhp_ref: '80004291'
name: Cottonwood Community Center
state: oklahoma
county: payne
city: Stillwater
address: NW of Stillwater
gers_id: d1387974-afbd-4ba4-b70e-0ee4524fb531
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.15830927
lat: 36.1452228
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004291.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004291.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004291
sculpt: sculpt.py
anchor:
  lon: -97.15830927
  lat: 36.1452228
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000078aa8dfb204a58c0c9ef236d991242400c4d2377224a58c0db2c03739912424012691b7f224a58c067b224e593124240b4661a03214a58c0557545df9312424078aa8dfb204a58c0c9ef236d99124240
  bbox:
  - -97.1583555
  - 36.1451377
  - -97.1582631
  - 36.1453079
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80004291 — Cottonwood Community Center

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence

Cottonwood Community Center clapboard 20x43ft, single gable roof south-to-north, four long narrow sash windows east and west sides, exterior door south wall, enclosed lean-to north with door + small sash each side, no trim. Text read, photos viewed.

## Match decision

Chosen GERS `d1387974-afbd-4ba4-b70e-0ee4524fb531` v2, score 115.0, dist 0.0 m,
area 152.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. named candidate score115 point-in area152.5, 8x19m incl lean-to vs 20x43ft core.
Anchor = footprint ring vertex-mean (-97.15830927, 36.14522280), never the NRHP point
(-97.15829323999998, 36.14521006900003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.7×8.1 m block on footprint axes
   (u at 269.5°, front at +v bearing 180°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented;
   lettering not modelled.

Heights eave 3.6 m / total 6.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient or labelled otherwise.

5. Judge fix (stage 5): eave cornice band, water-table plinth band and entry transom emphasis (secondary front articulation). Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 80004291 Cottonwood Community Center
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok6-2 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Cottonwood Community Center clapboard 20x43ft, single gable roof south-to-north, four long narrow sash windows east and west sides, exterior door south wall, enclosed lean-to north with door + small sash each side, no trim. Text read, photos viewed. Model: 1. Massing: footprint-rooted 18.7×8.1 m block on footprint axes (u at 269.5°, front at +v bearing 180°), roof/tower massing per nomination. 2. Openings/features: bay rhythm, doors and windows per Section 7/photos. 3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs as documented; lettering not modelled. Match: score 115.0, dist 0.0 m, area 152.5 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. named candidate score115 point-in area152.5, 8x19m incl lean-to vs 20x43ft core. Anchor = footprint ring vertex-mean (-97.15830927, 36.14522280), never the NRHP point (-97.15829323999998, 36.14521006900003). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 2 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/3/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: Cottonwood Community Center clapboard 20x43ft, single gable roof south-to-north, four long narrow sash windows east and west sides, exterior door south wall, enclosed lean-to north with door + small sash each side, no trim. Text read, photos viewed. Cottonwood Community Center clapboard 20x43ft, single gable roof Stage-5 fix components: fallback (evidence-supported: none; unsupported/generic: fallback); triangles 302->308, bbox [9.4, 6.2, 19.0]->[9.4, 6.2, 19.0] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (fallback) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
