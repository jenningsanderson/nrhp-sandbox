---
nrhp_ref: '78002241'
name: Seawell-Ross-Isom House
state: oklahoma
county: muskogee
city: Fort Gibson
address: Beauregard and Elm Sts.
gers_id: 2f85c4ae-ccf7-47e7-aeec-64b57fa3d666
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: rejected 1947m2
  Fort Gibson complex polygon; chose 170m2 footprint exactly matching 38x48ft, 34.5m
  from point'
lon: -95.25650455
lat: 35.80360225
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002241.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002241.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002241
sculpt: sculpt.py
anchor:
  lon: -95.25650455
  lat: 35.80360225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000fe9f1e366cd057c007c8e1dddbe64140e7ab3f1d6ad057c0a80d98d1d9e641403b2300ee68d057c0eef5a402dde641405217df066bd057c04cb0ee0edfe64140fe9f1e366cd057c007c8e1dddbe64140
  bbox:
  - -95.2566047
  - 35.8035223
  - -95.2564044
  - 35.8036822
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
    noted, iteration continues; awaiting independent judge; identity_held: rejected
    1947m2 Fort Gibson complex polygon; chose 170m2 footprint exactly matching 38x48ft,
    34.5m from point'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78002241 — Seawell-Ross-Isom House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

Log house core 18x30ft with back-to-back fireplaces/central chimney; 1909 porches/rooms three sides under new roof making 38x48ft rectangle, 18x42ft attic.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `2f85c4ae-ccf7-47e7-aeec-64b57fa3d666` v4, score 5.5, dist 34.5 m,
area 170 m², name None, sources Microsoft ML Buildings.
identity_held: rejected 1947m2 Fort Gibson complex polygon; chose 170m2 footprint exactly matching 38x48ft, 34.5m from point
Anchor = footprint ring vertex-mean (-95.25650455, 35.80360225), never the NRHP point
(-95.25677226099998, 35.80392497300005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.6×13.5 m block on footprint axes (u at 58.8°, front +v),
   hip roof, eave 3.4 m / total 5.8 m.
2. Openings/features: 4 front / 4 side bays over 1 floor band(s); porch_full,chimney1.
3. Refinement: wood wall palette [0.86, 0.82, 0.72, 1], roof [0.38, 0.34, 0.3, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: rejected 1947m2 Fort Gibson complex polygon; chose 170m2 footprint exactly matching 38x48ft, 34.5m from point") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 78002241 Seawell-Ross-Isom House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: rejected 1947m2 Fort Gibson complex polygon; chose 170m2 footprint exactly matching 38x48ft, 34.5m from point
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Log house core 18x30ft with back-to-back fireplaces/central chimney; 1909 porches/rooms three sides under new roof making 38x48ft rectangle, 18x42ft attic. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose extraction timed out under shared CPU — those models are text-dominant and labelled as such her Model: 1. Massing: footprint-rooted 12.6×13.5 m block on footprint axes (u at 58.8°, front +v), hip roof, eave 3.4 m / total 5.8 m. 2. Openings/features: 4 front / 4 side bays over 1 floor band(s); porch_full,chimney1. 3. Refinement: wood wall palette [0.86, 0.82, 0.72, 1], roof [0.38, 0.34, 0.3, 1], water table, bands; lette Match: score 5.5, dist 34.5 m, area 170 m², name None, sources Microsoft ML Buildings. identity_held: rejected 1947m2 Fort Gibson complex polygon; chose 170m2 footprint exactly matching 38x48ft, 34.5m from point Anchor = footprint ring vertex-mean (-95.25650455, 35.80360225), never the NRHP point (-95.2567 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: rejected 1947m2 Fort Gibson complex polygon; chose 170m2 footprint exactly matching 38x48ft, 34.5m from point
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 render spot-checked (pipeline/render_gltf_png.py) plus stage-5 vs stage-3 geometry, against README/JUDGE nomination evidence summary: Log house core 18x30ft with back-to-back fireplaces/central chimney; 1909 porches/rooms three sides under new roof making 38x48ft rectangle, 18x42ft attic. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans Stage-5 fix components: porch_gable, reveals (evidence-supported: reveals; unsupported/generic: porch_gable); triangles 712->724, bbox [21.2, 6.3, 20.1]->[21.2, 6.3, 20.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (porch_gable) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
