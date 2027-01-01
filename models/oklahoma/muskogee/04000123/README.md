---
nrhp_ref: '04000123'
name: St. Thomas Primitive Baptist Church
state: oklahoma
county: muskogee
city: Summit
address: 5th St., N of Jct. With Chimney Mountain Rd.
gers_id: 84d3a9b4-30e5-4715-96a4-9baf907dde15
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.42465963
lat: 35.66924611
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000123.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000123.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000123
sculpt: sculpt.py
anchor:
  lon: -95.42465963
  lat: 35.66924611
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000249232f32edb57c01ff87365abd54140eea9e6832fdb57c0d8310972abd54140359e639b2fdb57c0091e3a98a8d5414077908df62edb57c0bc24ce8aa8d54140ca8ee8f92edb57c04b557f29a8d54140a2a5e14a2cdb57c098f2c6eea7d54140fba82b442cdb57c0eb048fcaa8d54140c66757c62bdb57c0f1097ec0a8d54140848fd2b62bdb57c07f1a52a0aad541403d6aa7412cdb57c0a39410acaad5414001ae1a3a2cdb57c05be21291abd54140d093d7ef2edb57c00d45cbcbabd54140249232f32edb57c01ff87365abd54140
  bbox:
  - -95.4247807
  - 35.6691874
  - -95.4245431
  - 35.6693053
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04000123 — St. Thomas Primitive Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1929-30 one-story front-gabled sandstone church 60x40ft, asphalt roof, gabled entry porch on stone piers, rectangular sash windows along sides, small gable vent. Photos viewed.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `84d3a9b4-30e5-4715-96a4-9baf907dde15` v4, score 90.0, dist 0.0 m,
area 233 m², name None, sources OpenStreetMap, Microsoft ML Buildings.
Meets brief score/margin rule.
Anchor = footprint ring vertex-mean (-95.42465963, 35.66924611), never the NRHP point
(-95.42458659099998, 35.66923288700008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.5×21.1 m block on footprint axes (u at 86.2°, front +v),
   gable_v roof, eave 3.6 m / total 6.2 m.
2. Openings/features: 3 front / 5 side bays over 1 floor band(s); porch_gable,steps.
3. Refinement: stone wall palette [0.55, 0.48, 0.4, 1], roof [0.75, 0.75, 0.72, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 04000123 St. Thomas Primitive Baptist Church
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1929-30 one-story front-gabled sandstone church 60x40ft, asphalt roof, gabled entry porch on stone piers, rectangular sash windows along sides, small gable vent. Photos viewed. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose extraction timed out under shared CPU — those models are text-dominant and Model: 1. Massing: footprint-rooted 12.5×21.1 m block on footprint axes (u at 86.2°, front +v), gable_v roof, eave 3.6 m / total 6.2 m. 2. Openings/features: 3 front / 5 side bays over 1 floor band(s); porch_gable,steps. 3. Refinement: stone wall palette [0.55, 0.48, 0.4, 1], roof [0.75, 0.75, 0.72, 1], water table, bands; le Match: score 90.0, dist 0.0 m, area 233 m², name None, sources OpenStreetMap, Microsoft ML Buildings. Meets brief score/margin rule. Anchor = footprint ring vertex-mean (-95.42465963, 35.66924611), never the NRHP point (-95.42458659099998, 35.66923288700008). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1929-30 one-story front-gabled sandstone church 60x40ft, asphalt roof, gabled entry porch on stone piers, rectangular sash windows along sides, small gable vent. Photos viewed. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo Stage-5 fix components: porch_gable, pilaster, transom_sill, parapet (evidence-supported: porch_gable; unsupported/generic: pilaster, transom_sill, parapet); triangles 540->560, bbox [24.9, 6.2, 14.7]->[24.9, 6.2, 14.7] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
