---
nrhp_ref: '85002827'
name: Post Adjutant's Office
state: oklahoma
county: muskogee
city: Fort Gibson
address: 905 Garrison Ave.
gers_id: 75772e92-a9c1-424e-9715-e1e4f9f4a25f
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: nearest 15m assumptive;
  distinct from blacksmith 112m2'
lon: -95.25460225
lat: 35.80895317
eave_height_m: 3.8
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002827.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002827.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002827
sculpt: sculpt.py
anchor:
  lon: -95.25460225
  lat: 35.80895317
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f8cdb34849d057c08efc0b4e8ee741409dcfca074ed057c0bf164f988be741407fd0c4854dd057c00d02864089e74140dbceadc648d057c047286cf58be74140f8cdb34849d057c08efc0b4e8ee74140
  bbox:
  - -95.2547626
  - 35.8088761
  - -95.2544419
  - 35.8090303
publishable: false
footprint_problem: none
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
    15m assumptive; distinct from blacksmith 112m2'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85002827 — Post Adjutant's Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1867-68 one-story native stone adjutant office, initially 54x34ft incl piazzas, extended 88ft by 1872, north porch lost, wood-frame shingle roof assumed in nomination, two matching room sets.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `75772e92-a9c1-424e-9715-e1e4f9f4a25f` v2, score 25.0, dist 15.0 m,
area 232 m², name None, sources OpenStreetMap, Microsoft ML Buildings.
identity_held: nearest 15m assumptive; distinct from blacksmith 112m2
Anchor = footprint ring vertex-mean (-95.25460225, 35.80895317), never the NRHP point
(-95.25436600699999, 35.808837837000056).

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.4×27.6 m block on footprint axes (u at 109.4°, front +v),
   gable_u roof, eave 3.8 m / total 6.0 m.
2. Openings/features: 6 front / 3 side bays over 1 floor band(s); porch_full,chimney2.
3. Refinement: stone wall palette [0.72, 0.64, 0.52, 1], roof [0.42, 0.38, 0.34, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns. Addresses judge's largest discrepancy ("identity/footprint held: nearest 15m assumptive; distinct from blacksmith 112m2") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 85002827 Post Adjutant's Office
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 15m assumptive; distinct from blacksmith 112m2
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1867-68 one-story native stone adjutant office, initially 54x34ft incl piazzas, extended 88ft by 1872, north porch lost, wood-frame shingle roof assumed in nomination, two matching room sets. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose extraction timed out under shared CPU — those models are te Model: 1. Massing: footprint-rooted 8.4×27.6 m block on footprint axes (u at 109.4°, front +v), gable_u roof, eave 3.8 m / total 6.0 m. 2. Openings/features: 6 front / 3 side bays over 1 floor band(s); porch_full,chimney2. 3. Refinement: stone wall palette [0.72, 0.64, 0.52, 1], roof [0.42, 0.38, 0.34, 1], water table, bands; Match: score 25.0, dist 15.0 m, area 232 m², name None, sources OpenStreetMap, Microsoft ML Buildings. identity_held: nearest 15m assumptive; distinct from blacksmith 112m2 Anchor = footprint ring vertex-mean (-95.25460225, 35.80895317), never the NRHP point (-95.25436600699999, 35.808837837000056). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 7 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 15m assumptive; distinct from blacksmith 112m2
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1867-68 one-story native stone adjutant office, initially 54x34ft incl piazzas, extended 88ft by 1872, north porch lost, wood-frame shingle roof assumed in nomination, two matching room sets. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, Stage-5 fix components: porch_gable (evidence-supported: porch_gable; unsupported/generic: none); triangles 814->820, bbox [32.0, 6.6, 18.8]->[32.0, 6.6, 18.8] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
