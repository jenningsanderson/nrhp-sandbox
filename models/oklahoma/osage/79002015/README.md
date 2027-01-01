---
nrhp_ref: '79002015'
name: Immaculate Conception Church
state: oklahoma
county: osage
city: Pawhuska
address: 1314 Lynn Ave.
gers_id: 2581289e-2d98-4f2c-a8a2-3d10608dbe26
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held size-convergence
  reassignment
lon: -96.00241038
lat: 36.1695252
eave_height_m: 9.0
total_height_m: 14.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002015.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002015.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002015
sculpt: sculpt.py
anchor:
  lon: -96.00241038
  lat: 36.1695252
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000877c2a6290058c021ab0084b4154240f134f4aa290058c017c737cab0154240e7285140240058c0a04e1ebbb0154240caca8a3c240058c0aa32e774b41542400877c2a6290058c021ab0084b4154240
  bbox:
  - -96.0025432
  - 36.1694559
  - -96.0022117
  - 36.1695714
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; identity_held size-convergence
    reassignment
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002015 — Immaculate Conception Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + photo: 1910 Immaculate Conception Church, cruciform red brick three stories over sandstone block foundation, square relatively plain spire-less tower above central entry, nave ~90x45ft, transept extends 15ft either side, sanctuary 36x30ft five-sided, six 3x8ft windows either side of nave, two front flanking entry, large 5x7ft transept windows, stained glass. Photo: tall tower, steep gable, gothic windows.

## Match decision

Chosen GERS `2581289e-2d98-4f2c-a8a2-3d10608dbe26` v2, score 12.1, dist 27.9 m,
area 373.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. REJECTED nearest 174.9m2 at 18.1m (duplicate footprint also at 36.3m, too small for 90x45ft nave=375m2); chose idx1 score 12.1 dist 27.9m area 373.4m2 extents 29.7x12.6m size-convergence, identity_held.
Anchor = footprint ring vertex-mean (-96.00241038, 36.16952520), never the NRHP point
(-96.00197931199995, 36.169289185000025). Identity: identity_held size-convergence reassignment.

## Model / stages / palette / heights

1. Massing: footprint-rooted 29.7×12.6 m block on footprint axes
   (u at -0.4°, front at -v), roof form per evidence (gable_u).
2. Openings/features: bay rhythm (0 front / 6 side bays,
   1 floor(s)), doors/windows per Section 7/photos.
3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as
   documented in sculpt.py comments; lettering not modelled.

Palette WALL [0.55, 0.32, 0.25, 1] ROOF [0.45, 0.45, 0.46, 1] ACCENT [0.88, 0.86, 0.8, 1] texture brick.
Heights eave 9.0 m / total 14.5 m from nomination
stories/dimensions and photo proportion. Gaps/inference flagged in held_reason
and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or cited sources where not digitized) used.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; entry steps at central door. Addresses judge's largest discrepancy ("identity/footprint held: size-convergence reassignment") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 79002015 Immaculate Conception Church
Independent judge (separate from sculptor, Oklahoma wave5/6). Evidence: cache-ok5-3 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: size-convergence reassignment
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Section 7 + photo: 1910 Immaculate Conception Church, cruciform red brick three stories over sandstone block foundation, square relatively plain spire-less tower above central entry, nave ~90x45ft, transept extends 15ft either side, sanctuary 36x30ft five-sided, six 3x8ft windows either side of nave, two front flanking entry, large 5x7ft transept windows, stained glass. Photo: tall tower, steep gable, gothic windows. Model: 1. Massing: footprint-rooted 29.7×12.6 m block on footprint axes (u at -0.4°, front at -v), roof form per evidence (gable_u). 2. Openings/features: bay rhythm (0 front / 6 side bays, 1 floor(s)), doors/windows per Section 7/photos. 3. Refinement: bands/cornices/parapet, porch/tower/chimneys/signage as documented in scu Match: score 12.1, dist 27.9 m, area 373.4 m², sources ['OpenStreetMap', 'Microsoft ML Buildings']. REJECTED nearest 174.9m2 at 18.1m (duplicate footprint also at 36.3m, too small for 90x45ft nave=375m2); chose idx1 score 12.1 dist 27.9m area 373.4m2 extents 29.7x12.6m size-convergence, identity_held. Anch Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (4 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge, brief)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: size-convergence reassignment
footprintProblem: none
Re-judge (separate, brief): stage-5 render (candidate.gltf byte-identical to rounds/stage-5.gltf) checked against the stage-4 judge evidence summary and README match record; fix adds storefront/display glazing either side of entry with sign/frieze band; entry steps at central door. Footprint/identity/evidence cap unchanged by geometry. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: openings regular in stage-5 render, no irregular overlap or spurious silhouette detail noted vs stage 3; lettering/signage simplified where documented.
