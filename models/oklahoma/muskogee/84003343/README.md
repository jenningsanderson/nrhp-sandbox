---
nrhp_ref: '84003343'
name: Welch, J. C., House
state: oklahoma
county: muskogee
city: Muskogee
address: 1403 W. Okmulgee St.
gers_id: e6ae86b6-52f2-448e-85bc-f9c0101ae685
overture_version: 4
status: finished
held_reason: null
lon: -95.38639321
lat: 35.75363336
eave_height_m: 9
total_height_m: 12
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003343.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003343.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003343
sculpt: sculpt.py
anchor:
  lon: -95.38639321
  lat: 35.75363336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000367c66a4b9d857c0888f3e9c76e041407e5c76e3b8d857c0b2b2c75576e0414084054191b8d857c0fe8b56a478e04140d00f7e3dbad857c0b67d344179e04140416c9f44bad857c0aa17320d79e04140a0b65730bbd857c08c2c996379e041400b3c9c65bbd857c06feb13e577e04140172cd505bcd857c0b70da32078e0414040f09d3dbcd857c06415809076e041403bee4a81bbd857c0b8b7b64b76e04140e15d2ee2bbd857c05412239573e041401edbd726bad857c08ae365f272e04140367c66a4b9d857c0888f3e9c76e04140
  bbox:
  - -95.3864893
  - 35.7535079
  - -95.3862651
  - 35.7537045
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003343 — Welch, J. C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

Three-story red-brick Territorial home, limestone/wood trim, balustraded one-story north portico four Tuscan columns, NW porch two Tuscan columns, hipped roof balustraded deck, limestone quoining/lintels, dentil cornices, floriated leaded glass, louvered shutters north.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `e6ae86b6-52f2-448e-85bc-f9c0101ae685` v4, score 90.0, dist 0.0 m,
area 258 m², name None, sources Microsoft ML Buildings.
Meets brief score/margin rule.
Anchor = footprint ring vertex-mean (-95.38639321, 35.75363336), never the NRHP point
(-95.38628450099998, 35.75364926700007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.0×24.2 m block on footprint axes (u at 148.0°, front +v),
   hip roof, eave 9 m / total 12 m.
2. Openings/features: 4 front / 4 side bays over 3 floor band(s); portico4,chimney1,band.
3. Refinement: brick wall palette [0.56, 0.3, 0.24, 1], roof [0.4, 0.36, 0.32, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

## Judge reviews

# Judge — 84003343 Welch, J. C., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: Three-story red-brick Territorial home, limestone/wood trim, balustraded one-story north portico four Tuscan columns, NW porch two Tuscan columns, hipped roof balustraded deck, limestone quoining/lintels, dentil cornices, floriated leaded glass, louvered shutters north. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs ar Model: 1. Massing: footprint-rooted 18.0×24.2 m block on footprint axes (u at 148.0°, front +v), hip roof, eave 9 m / total 12 m. 2. Openings/features: 4 front / 4 side bays over 3 floor band(s); portico4,chimney1,band. 3. Refinement: brick wall palette [0.56, 0.3, 0.24, 1], roof [0.4, 0.36, 0.32, 1], water table, bands; lett Match: score 90.0, dist 0.0 m, area 258 m², name None, sources Microsoft ML Buildings. Meets brief score/margin rule. Anchor = footprint ring vertex-mean (-95.38639321, 35.75363336), never the NRHP point (-95.38628450099998, 35.75364926700007). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 6 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
