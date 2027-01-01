---
nrhp_ref: '14000053'
name: Masonic Temple
state: oklahoma
county: muskogee
city: Muskogee
address: 121 S. 6th St.
gers_id: 41368e43-c253-4700-8333-d07452e4213c
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.37671641
lat: 35.74975287
eave_height_m: 9
total_height_m: 13
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000053.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000053.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000053
sculpt: sculpt.py
anchor:
  lon: -95.37671641
  lat: 35.74975287
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000007f2b7ef81ed857c05471e316f3df41403622180717d857c05669e624efdf4140a2b030e914d857c003d0285dfadf4140032a77fa1cd857c00d10165ffedf4140805fc88f1dd857c0a3db5c46fbdf4140509374281ed857c0f635dc91fbdf414049a2f20a1fd857c0ff4c73e1f6df41402c5ed1521ed857c0a0ba0386f6df41407f2b7ef81ed857c05471e316f3df4140
  bbox:
  - -95.3768947
  - 35.7494856
  - -95.3762763
  - 35.7499503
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

# 14000053 — Masonic Temple

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1925 two-story over raised basement gray limestone Classical Revival Masonic Temple, flat+gable roof, central block with wings, Classical portico east, detailed entablature, gabled temple-like projection from flat roof center, steel windows mainly basement.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `41368e43-c253-4700-8333-d07452e4213c` v3, score 106.7, dist 0.0 m,
area 1890 m², name Masonic Lodge, sources OpenStreetMap, Microsoft ML Buildings.
Meets brief score/margin rule.
Anchor = footprint ring vertex-mean (-95.37671641, 35.74975287), never the NRHP point
(-95.37659099999996, 35.74974400000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 38×50 m block on footprint axes (u at 71.1°, front +v),
   flat roof, eave 9 m / total 13 m.
2. Openings/features: 7 front / 9 side bays over 2 floor band(s); portico6,pediment_roof,steps,band.
3. Refinement: stone wall palette [0.72, 0.7, 0.66, 1], roof [0.45, 0.44, 0.42, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 14000053 Masonic Temple
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1925 two-story over raised basement gray limestone Classical Revival Masonic Temple, flat+gable roof, central block with wings, Classical portico east, detailed entablature, gabled temple-like projection from flat roof center, steel windows mainly basement. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans Model: 1. Massing: footprint-rooted 38×50 m block on footprint axes (u at 71.1°, front +v), flat roof, eave 9 m / total 13 m. 2. Openings/features: 7 front / 9 side bays over 2 floor band(s); portico6,pediment_roof,steps,band. 3. Refinement: stone wall palette [0.72, 0.7, 0.66, 1], roof [0.45, 0.44, 0.42, 1], water table, ban Match: score 106.7, dist 0.0 m, area 1890 m², name Masonic Lodge, sources OpenStreetMap, Microsoft ML Buildings. Meets brief score/margin rule. Anchor = footprint ring vertex-mean (-95.37671641, 35.74975287), never the NRHP point (-95.37659099999996, 35.74974400000008). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/2.5/3.5/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: 1925 two-story over raised basement gray limestone Classical Revival Masonic Temple, flat+gable roof, central block with wings, Classical portico east, detailed entablature, gabled temple-like projection from flat roof center, steel windows mainly basement. Evidence quality: nomination Text read for all; Photos PDF Stage-5 fix components: porch_gable, pilaster, transom_sill, parapet (evidence-supported: porch_gable; unsupported/generic: pilaster, transom_sill, parapet); triangles 1820->1840, bbox [59.9, 13, 52.5]->[59.9, 13, 52.5] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
