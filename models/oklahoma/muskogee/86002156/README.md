---
nrhp_ref: '86002156'
name: Surety Building
state: oklahoma
county: muskogee
city: Muskogee
address: 117 N. Third
gers_id: 6c264da1-c902-4f24-96e1-f770d94dd44e
overture_version: 1
status: finished
held_reason: null
lon: -95.37141176
lat: 35.7492937
eave_height_m: 25
total_height_m: 26.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002156.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002156.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002156
sculpt: sculpt.py
anchor:
  lon: -95.37141176
  lat: 35.7492937
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000fcba1d2bc2d757c0fe710c12ecdf41406c5386bbc4d757c00900e9f6eddf41407d76c075c5d757c0bdca3560ebdf4140e3e2a8dcc4d757c040c3f6eeeadf414024fdace8c5d757c078a0a932e7df414029d1ed80c6d757c060e811a3e7df4140d0ca074ec7d757c0675595c7e4df41402a920abec4d757c0f1868fe3e2df4140fcba1d2bc2d757c0fe710c12ecdf4140
  bbox:
  - -95.3715396
  - 35.7491116
  - -95.3712261
  - 35.7494496
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002156 — Surety Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1910 eight-story red-brick/marble/glazed terra-cotta Surety Building ~55x120ft flat roof, marble first-floor base north/east large display windows canopied entries terra-cotta foliage/gargoyles, ornate second-floor cornice, paired 1/1 windows floors2-8 (east three bands, north seven), elaborate eighth lintels/keys, rear ribbon windows/fire escape.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `6c264da1-c902-4f24-96e1-f770d94dd44e` v1, score 34.7, dist 5.3 m,
area 478 m², name Surity Apartments, sources OpenStreetMap.
score34.7 dist5.3m named Surity Apartments
Anchor = footprint ring vertex-mean (-95.37141176, 35.74929370), never the NRHP point
(-95.37155700799997, 35.749253235000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted 20×36 m block on footprint axes (u at 155.9°, front +v),
   flat roof, eave 25 m / total 26.5 m.
2. Openings/features: 7 front / 3 side bays over 8 floor band(s); band,canopy,steps.
3. Refinement: brick wall palette [0.56, 0.3, 0.24, 1], roof [0.42, 0.4, 0.38, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): storefront/display glazing either side of entry with sign/frieze band; ribbon/clerestory glazing band across front. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 86002156 Surety Building
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1910 eight-story red-brick/marble/glazed terra-cotta Surety Building ~55x120ft flat roof, marble first-floor base north/east large display windows canopied entries terra-cotta foliage/gargoyles, ornate second-floor cornice, paired 1/1 windows floors2-8 (east three bands, north seven), elaborate eighth lintels/keys, rear ribbon windows/fire escape. Evidence quality: nomination Text read for all; Photos PDF fetched seq Model: 1. Massing: footprint-rooted 20×36 m block on footprint axes (u at 155.9°, front +v), flat roof, eave 25 m / total 26.5 m. 2. Openings/features: 7 front / 3 side bays over 8 floor band(s); band,canopy,steps. 3. Refinement: brick wall palette [0.56, 0.3, 0.24, 1], roof [0.42, 0.4, 0.38, 1], water table, bands; lettering Match: score 34.7, dist 5.3 m, area 478 m², name Surity Apartments, sources OpenStreetMap. score34.7 dist5.3m named Surity Apartments Anchor = footprint ring vertex-mean (-95.37141176, 35.74929370), never the NRHP point (-95.37155700799997, 35.749253235000026). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: residual: openings regularised and secondary documented detail simplified vs nomination/photo (mitigated by stage-5 openings, features credit; secondary detail remains simplified, footprint fit 3.5)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1910 eight-story red-brick/marble/glazed terra-cotta Surety Building ~55x120ft flat roof, marble first-floor base north/east large display windows canopied entries terra-cotta foliage/gargoyles, ornate second-floor cornice, paired 1/1 windows floors2-8 (east three bands, north seven), elaborate eighth lintels/keys, Stage-5 fix components: storefront, ribbon (evidence-supported: storefront, ribbon; unsupported/generic: none); triangles 2764->2826, bbox [33.3, 25.4, 41.3]->[33.3, 25.4, 41.3] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
