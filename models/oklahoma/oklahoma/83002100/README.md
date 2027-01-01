---
nrhp_ref: '83002100'
name: Kingman-More Building
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 100 E. California Ave.
gers_id: ee44cc52-1596-465b-9cfc-a7e625668d53
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -97.51023443
lat: 35.46497682
eave_height_m: 16
total_height_m: 17
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002100.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002100.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002100
sculpt: sculpt.py
anchor:
  lon: -97.51023443
  lat: 35.46497682
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000f8003851a66058c03059260d7fbb4140f2cd3637a66058c0bf164f988bbb414092466007a96058c0ca4e3fa88bbb414080208a13a96058c0aa4885b185bb414098796121a96058c03c91161d7fbb4140f8003851a66058c03059260d7fbb4140
  bbox:
  - -97.5103229
  - 35.4648148
  - -97.510145
  - 35.4651995
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 4.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002100 — Kingman-More Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Four-story red-brick Kingman-Moore/Fox-Vliet, north/west street facades, plain south/east; windows aligned creating pilasters, ground corbelled band/limestone band, glass-block industrial windows lower floors, ornate limestone double corner entry with floral planters, FOX-VLIET vertical sign and roof sign in photo.

## Match decision

Chosen GERS `ee44cc52-1596-465b-9cfc-a7e625668d53` v1, score 90.0, dist 0.0 m,
area 658.8 m², candidate name None, sources ['OpenStreetMap'].
Split footprint: point-in east segment plus adjacent west segment together form building; both in FOOTPRINTS, modelled full width.
Anchor = footprint ring vertex-mean (-97.51023443, 35.46497682), never the NRHP point
(-97.51030968599997, 35.46512383600003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 40.3×42.5 m block (u at 0°, front at +v), roof form per nomination/photo.
2. Openings/features: 8 front bays, 7 side bays, 4 floor(s), rect openings, centred entry.
3. Refinement: documented features (cornice,sign,cornerdoor); sign lettering not modelled.

Heights eave 16 m / total 17 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): pilaster/buttress strips at front corners and centre; sign/frieze band (lettering not modelled). Addresses judge's largest discrepancy ("footprint too-small per README match record; modelled portion/identity needs footprint verification") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83002100 Kingman-More Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/3.5/3.5/3.5/2 = 3.10
Verdict: HELD
Largest discrepancy: footprint too-small per README match record; modelled portion/identity needs footprint verification
footprintProblem: too-small
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Four-story red-brick Kingman-Moore/Fox-Vliet, north/west street facades, plain south/east; windows aligned creating pilasters, ground corbelled band/limestone band, glass-block industrial windows lower floors, ornate limestone double corner entry with floral planters, FOX-VLIET vertical sign and roof sign in photo. Model: 1. Massing: footprint-rooted 40.3×42.5 m block (u at 0°, front at +v), roof form per nomination/photo. 2. Openings/features: 8 front bays, 7 side bays, 4 floor(s), rect openings, centred entry. 3. Refinement: documented features (cornice,sign,cornerdoor); sign lettering not modelled. Match: score 90.0, dist 0.0 m, area 658.8 m², candidate name None, sources ['OpenStreetMap']. Split footprint: point-in east segment plus adjacent west segment together form building; both in FOOTPRINTS, modelled full width. Anchor = footprint ring vertex-mean (-97.51023443, 35.46497682), never the NRHP po Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (14 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3.5/4/3.5/2 = 3.20
Verdict: HELD
Largest discrepancy: footprint too-small per README match record; modelled portion/identity needs footprint verification
footprintProblem: too-small
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: Four-story red-brick Kingman-Moore/Fox-Vliet, north/west street facades, plain south/east; windows aligned creating pilasters, ground corbelled band/limestone band, glass-block industrial windows lower floors, ornate limestone double corner entry with floral planters, FOX-VLIET vertical sign and roof sign in Stage-5 fix components: pilaster, sign (evidence-supported: pilaster, sign; unsupported/generic: none); triangles 1908->1916, bbox [40.6, 17.3, 42.8]->[40.6, 17.3, 42.8] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
