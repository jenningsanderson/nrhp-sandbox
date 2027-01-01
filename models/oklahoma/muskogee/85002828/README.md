---
nrhp_ref: '85002828'
name: Administration Building--Post Hospital
state: oklahoma
county: muskogee
city: Fort Gibson
address: 803 Garrison Ave.
gers_id: e5cb73c7-188f-4ffb-89cb-80384aa9ffe9
overture_version: 1
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: nearest 11.4m assumptive;
  complex, admin only'
lon: -95.25339282
lat: 35.80698598
eave_height_m: 7
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002828.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002828.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002828
sculpt: sculpt.py
anchor:
  lon: -95.25339282
  lat: 35.80698598
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000085b2f0f535d057c0f2c528194ae741402b9501b136d057c079f9e7b34de741407ecfa33d39d057c0f7065f984ce741405453927538d057c0ed2296de48e7414085b2f0f535d057c0f2c528194ae74140
  bbox:
  - -95.2534937
  - 35.8069113
  - -95.2532935
  - 35.8070588
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality
    noted, iteration continues; awaiting independent judge; identity_held: nearest
    11.4m assumptive; complex, admin only'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002828 — Administration Building--Post Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1867 wooden post hospital administration building, remaining portion of two-story admin + one-story ward/kitchen wings (wings gone/not modelled), War Dept Circular #4 plan, piazza form.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `e5cb73c7-188f-4ffb-89cb-80384aa9ffe9` v1, score 28.6, dist 11.4 m,
area 188 m², name None, sources OpenStreetMap.
identity_held: nearest 11.4m assumptive; complex, admin only
Anchor = footprint ring vertex-mean (-95.25339282, 35.80698598), never the NRHP point
(-95.25320396399997, 35.806876482000064).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.5×17.3 m block on footprint axes (u at 94.7°, front +v),
   hip roof, eave 7 m / total 9.6 m.
2. Openings/features: 5 front / 4 side bays over 2 floor band(s); porch_full,chimney2.
3. Refinement: wood wall palette [0.88, 0.84, 0.74, 1], roof [0.4, 0.36, 0.32, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: nearest 11.4m assumptive; complex, admin only") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 85002828 Administration Building--Post Hospital
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 11.4m assumptive; complex, admin only
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1867 wooden post hospital administration building, remaining portion of two-story admin + one-story ward/kitchen wings (wings gone/not modelled), War Dept Circular #4 plan, piazza form. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose extraction timed out under shared CPU — those models are text-dom Model: 1. Massing: footprint-rooted 15.5×17.3 m block on footprint axes (u at 94.7°, front +v), hip roof, eave 7 m / total 9.6 m. 2. Openings/features: 5 front / 4 side bays over 2 floor band(s); porch_full,chimney2. 3. Refinement: wood wall palette [0.88, 0.84, 0.74, 1], roof [0.4, 0.36, 0.32, 1], water table, bands; letteri Match: score 28.6, dist 11.4 m, area 188 m², name None, sources OpenStreetMap. identity_held: nearest 11.4m assumptive; complex, admin only Anchor = footprint ring vertex-mean (-95.25339282, 35.80698598), never the NRHP point (-95.25320396399997, 35.806876482000064). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 11.4m assumptive; complex, admin only
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1867 wooden post hospital administration building, remaining portion of two-story admin + one-story ward/kitchen wings (wings gone/not modelled), War Dept Circular #4 plan, piazza form. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, Stage-5 fix components: reveals (evidence-supported: reveals; unsupported/generic: none); triangles 1070->1076, bbox [21.7, 10.2, 17.9]->[21.7, 10.2, 17.9] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
