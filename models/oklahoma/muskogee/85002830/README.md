---
nrhp_ref: '85002830'
name: Commandant's Quarters
state: oklahoma
county: muskogee
city: Fort Gibson
address: 905 Coppinger Ave.
gers_id: 92defd2c-d8ba-4adc-a2ba-d634c1a16758
overture_version: 2
status: finished
held_reason: null
lon: -95.2523102
lat: 35.8091333
eave_height_m: 8
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002830.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002830.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002830
sculpt: sculpt.py
anchor:
  lon: -95.2523102
  lat: 35.8091333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000db8b683b26d057c0340d2f2d8fe741408260449124d057c00ad0002890e74140642df47725d057c0908df62e94e74140bc58182227d057c0bbca243493e74140db8b683b26d057c0340d2f2d8fe74140
  bbox:
  - -95.2523885
  - 35.8090569
  - -95.2522319
  - 35.8092097
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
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

# 85002830 — Commandant's Quarters

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1868-70 2.5-story massive native stone commandant quarters 46x40ft English basement, hip roof widow's walk, four massive chimneys two sides, small 2/2 upper windows above hipped piazza roof, four 2/2 windows flanking large entry decorative transom, elevated open wooden piazza (later narrower entry porch).
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `92defd2c-d8ba-4adc-a2ba-d634c1a16758` v2, score 36.0, dist 4.0 m,
area 141 m², name None, sources OpenStreetMap, Microsoft ML Buildings.
score36 dist4m
Anchor = footprint ring vertex-mean (-95.25231020, 35.80913330), never the NRHP point
(-95.25238020799998, 35.80905535000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 9.7×14.5 m block on footprint axes (u at 19.9°, front +v),
   hip roof, eave 8 m / total 11.5 m.
2. Openings/features: 5 front / 4 side bays over 2 floor band(s); porch_full,chimney4,widowwalk.
3. Refinement: stone wall palette [0.72, 0.64, 0.52, 1], roof [0.4, 0.36, 0.32, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

## Judge reviews

# Judge — 85002830 Commandant's Quarters
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/3.5 = 3.50
Verdict: PASS
Largest discrepancy: openings regularised and secondary documented detail simplified vs nomination/photo
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1868-70 2.5-story massive native stone commandant quarters 46x40ft English basement, hip roof widow's walk, four massive chimneys two sides, small 2/2 upper windows above hipped piazza roof, four 2/2 windows flanking large entry decorative transom, elevated open wooden piazza (later narrower entry porch). Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for Model: 1. Massing: footprint-rooted 9.7×14.5 m block on footprint axes (u at 19.9°, front +v), hip roof, eave 8 m / total 11.5 m. 2. Openings/features: 5 front / 4 side bays over 2 floor band(s); porch_full,chimney4,widowwalk. 3. Refinement: stone wall palette [0.72, 0.64, 0.52, 1], roof [0.4, 0.36, 0.32, 1], water table, ban Match: score 36.0, dist 4.0 m, area 141 m², name None, sources OpenStreetMap, Microsoft ML Buildings. score36 dist4m Anchor = footprint ring vertex-mean (-95.25231020, 35.80913330), never the NRHP point (-95.25238020799998, 35.80905535000005). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 8 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.
