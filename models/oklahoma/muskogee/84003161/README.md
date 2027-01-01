---
nrhp_ref: '84003161'
name: DuBois, W.E.B., School
state: oklahoma
county: muskogee
city: Summit
address: Off US 69
gers_id: f9d1b3c4-2795-4e54-8f07-2da73405bd9c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.42344277
lat: 35.66816097
eave_height_m: 4.2
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003161.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003161.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003161
sculpt: sculpt.py
anchor:
  lon: -95.42344277
  lat: 35.66816097
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000000b69e8fa19db57c09170106388d54140c70e2a711ddb57c0674d87a988d541406201028c1ddb57c05dc5e23785d541409951e2291adb57c01ba842f284d5414052746e241adb57c09e1095a185d5414029e1534a19db57c06859f78f85d5414070bec74f19db57c0ecf593d684d541406c3b12d415db57c015191d9084d541400d05c7c015db57c06d58ae1287d54140f357c85c19db57c09733805c87d541400595a76219db57c0444fcaa486d541408d02e9071adb57c0914836b286d541400b69e8fa19db57c09170106388d54140
  bbox:
  - -95.4236784
  - 35.668108
  - -95.4232027
  - 35.6682331
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003161 — DuBois, W.E.B., School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

DuBois Elementary ~85x85ft, flat roof original/raised gable rear addition, random-coursed native stone original, red brick 1941 addition, concrete block 1950s, south facade round-arched entry double glass doors flanked bands of four windows.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `f9d1b3c4-2795-4e54-8f07-2da73405bd9c` v4, score 36.0, dist 4.0 m,
area 402 m², name None, sources OpenStreetMap, Microsoft ML Buildings.
score36; footprint 402m2 partial vs 85x85ft, complex additions
Anchor = footprint ring vertex-mean (-95.42344277, 35.66816097), never the NRHP point
(-95.42350785099995, 35.66826305600006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.6×43.0 m block on footprint axes (u at 84.3°, front +v),
   flat roof, eave 4.2 m / total 6.4 m.
2. Openings/features: 9 front / 6 side bays over 1 floor band(s); arch_entry,steps,band.
3. Refinement: stone wall palette [0.62, 0.54, 0.44, 1], roof [0.4, 0.38, 0.36, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): documented arched openings aligned on the front face; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("footprint complex: score36") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003161 DuBois, W.E.B., School
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/3 = 3.30
Verdict: HELD
Largest discrepancy: footprint complex: score36
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: DuBois Elementary ~85x85ft, flat roof original/raised gable rear addition, random-coursed native stone original, red brick 1941 addition, concrete block 1950s, south facade round-arched entry double glass doors flanked bands of four windows. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose extractio Model: 1. Massing: footprint-rooted 12.6×43.0 m block on footprint axes (u at 84.3°, front +v), flat roof, eave 4.2 m / total 6.4 m. 2. Openings/features: 9 front / 6 side bays over 1 floor band(s); arch_entry,steps,band. 3. Refinement: stone wall palette [0.62, 0.54, 0.44, 1], roof [0.4, 0.38, 0.36, 1], water table, bands; l Match: score 36.0, dist 4.0 m, area 402 m², name None, sources OpenStreetMap, Microsoft ML Buildings. score36; footprint 402m2 partial vs 85x85ft, complex additions Anchor = footprint ring vertex-mean (-95.42344277, 35.66816097), never the NRHP point (-95.42350785099995, 35.66826305600006). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: footprint complex: score36
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: DuBois Elementary ~85x85ft, flat roof original/raised gable rear addition, random-coursed native stone original, red brick 1941 addition, concrete block 1950s, south facade round-arched entry double glass doors flanked bands of four windows. Evidence quality: nomination Text read for all; Photos PDF fetched Stage-5 fix components: arches, reveals (evidence-supported: arches, reveals; unsupported/generic: none); triangles 828->908, bbox [44.8, 4.6, 17.1]->[44.8, 4.6, 17.1] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
