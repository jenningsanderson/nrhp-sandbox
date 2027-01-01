---
nrhp_ref: '84003338'
name: Ward Chapel AME Church
state: oklahoma
county: muskogee
city: Muskogee
address: 319 N. 9th St.
gers_id: 81a55c77-68d2-4195-b1b4-5e78c23318b3
overture_version: 4
status: finished
held_reason: null
lon: -95.37820253
lat: 35.7545659
eave_height_m: 5.5
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003338.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003338.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003338
sculpt: sculpt.py
anchor:
  lon: -95.37820253
  lat: 35.7545659
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000009386bfcb31d857c03c2707fd96e041408a3e7a1e37d857c034cef0b09ae041402b8fc93d38d857c0b9ecc67196e04140f8d2ca7333d857c073d6a71c93e0414003dda85f33d857c0f0afd46993e041403fe1ecd632d857c03e1f0a0b93e041409386bfcb31d857c03c2707fd96e04140
  bbox:
  - -95.3784327
  - 35.7544874
  - -95.3780393
  - 35.7547208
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

# 84003338 — Ward Chapel AME Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1904 1.5-story 90x44ft red brick painted yellow church, east gable+intersecting gable, west flat roof brick parapet, two 1.5-story square towers either side cross gable, NE tent roof finial weathervane, arched louvered tower openings ashlar sills.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `81a55c77-68d2-4195-b1b4-5e78c23318b3` v4, score 36.5, dist 3.5 m,
area 494 m², name None, sources Microsoft ML Buildings.
score36.5 dist3.5m
Anchor = footprint ring vertex-mean (-95.37820253, 35.75456590), never the NRHP point
(-95.37834862399995, 35.75452758700004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.3×33.3 m block on footprint axes (u at 60.0°, front +v),
   cross roof, eave 5.5 m / total 9.5 m.
2. Openings/features: 4 front / 7 side bays over 1 floor band(s); tower2_tent,steps.
3. Refinement: brick wall palette [0.78, 0.62, 0.34, 1], roof [0.38, 0.34, 0.32, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; cornice/parapet cap band and raised front parapet; documented arched openings aligned on the front face. Addresses judge's largest discrepancy ("openings regularised and secondary documented detail simplified vs nomination/photo") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003338 Ward Chapel AME Church
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/3.5 = 3.40
Verdict: HELD
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1904 1.5-story 90x44ft red brick painted yellow church, east gable+intersecting gable, west flat roof brick parapet, two 1.5-story square towers either side cross gable, NE tent roof finial weathervane, arched louvered tower openings ashlar sills. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose ext Model: 1. Massing: footprint-rooted 19.3×33.3 m block on footprint axes (u at 60.0°, front +v), cross roof, eave 5.5 m / total 9.5 m. 2. Openings/features: 4 front / 7 side bays over 1 floor band(s); tower2_tent,steps. 3. Refinement: brick wall palette [0.78, 0.62, 0.34, 1], roof [0.38, 0.34, 0.32, 1], water table, bands; let Match: score 36.5, dist 3.5 m, area 494 m², name None, sources Microsoft ML Buildings. score36.5 dist3.5m Anchor = footprint ring vertex-mean (-95.37820253, 35.75456590), never the NRHP point (-95.37834862399995, 35.75452758700004). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/3.5 = 3.60
Verdict: PASS
Largest discrepancy: residual: openings regularised and secondary documented detail simplified vs nomination/photo (mitigated by stage-5 openings, features credit; secondary detail remains simplified, footprint fit 3.5)
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1904 1.5-story 90x44ft red brick painted yellow church, east gable+intersecting gable, west flat roof brick parapet, two 1.5-story square towers either side cross gable, NE tent roof finial weathervane, arched louvered tower openings ashlar sills. Evidence quality: nomination Text read for all; Photos PDF fetched Stage-5 fix components: tower, parapet, arches (evidence-supported: tower, parapet, arches; unsupported/generic: none); triangles 694->812, bbox [40.0, 10.3, 34.6]->[40.0, 10.3, 34.6] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
