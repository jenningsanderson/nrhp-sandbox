---
nrhp_ref: '84003383'
name: First Christian Church
state: oklahoma
county: oklahoma
city: Oklahoma City
address: 1104 N. Robinson Ave.
gers_id: 68d28d55-22a4-4107-9a64-7b3938d50baa
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; unjudged stage-3 candidate; Rejected
  tiny west candidate and huge apartment footprint north; chose 1255 m2 church-complex
  footprint 34.5 m SE, score 5.5; identity_held, footprint complex.
lon: -97.52622433
lat: 35.47847109
eave_height_m: 13
total_height_m: 22
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003383.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003383.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003383
sculpt: sculpt.py
anchor:
  lon: -97.52622433
  lat: 35.47847109
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000130000001b1f775bb36158c0a5b50eb33cbd41401b1f775bb36158c08405419138bd414009bf7916a96158c04244c59338bd4140d31ee516a96158c08d6d08443ebd4140e4107173aa6158c08d6d08443ebd4140af70dc73aa6158c03fb61b333fbd4140972b723eab6158c03fb61b333fbd4140972b723eab6158c08bbdbca541bd4140972b723eab6158c04f43af9a42bd414043b4b16dac6158c0ba83d89942bd41407854466dac6158c038bf61a241bd41407854466dac6158c0da4ccf053fbd41402a6f4738ad6158c0458df8043fbd41402a6f4738ad6158c0bc4dc9833ebd41403c05af4cae6158c0278ef2823ebd41403c05af4cae6158c09eec66463fbd4140b157b329b26158c0092d90453fbd4140e6f74729b26158c0a5b50eb33cbd41401b1f775bb36158c0a5b50eb33cbd4140
  bbox:
  - -97.5265721
  - 35.4782888
  - -97.5259453
  - 35.4785951
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; awaiting independent judge; unjudged stage-3 candidate; Rejected
    tiny west candidate and huge apartment footprint north; chose 1255 m2 church-complex
    footprint 34.5 m SE, score 5.5; identity_held, footprint complex.
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003383 — First Christian Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1910 Neo-Classical Revival limestone church complex, western structure three levels rectangular/arched openings, hip/gable roof with raised dome on drum of 16 arched stained-glass windows, portholes, anthemion crown/finial, balustraded pedestal, domed corner cupolas, Corinthian pilasters, east columned portico/pediment and steps in photo.

## Match decision

Chosen GERS `68d28d55-22a4-4107-9a64-7b3938d50baa` v2, score 5.5, dist 34.5 m,
area 1254.7 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Rejected tiny west candidate and huge apartment footprint north; chose 1255 m2 church-complex footprint 34.5 m SE, score 5.5; identity_held, footprint complex.
Anchor = footprint ring vertex-mean (-97.52622433, 35.47847109), never the NRHP point
(-97.52681339299994, 35.478669549000074).

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.9×56.8 m block (u at -90°, front at +v), roof form per nomination/photo.
2. Openings/features: 7 front bays, 5 side bays, 3 floor(s), arch openings, centred entry.
3. Refinement: documented features (dome,cupolas,columns,steps); sign lettering not modelled.

Heights eave 13 m / total 22 m from documented floors and photo proportion.
Gaps/inference flagged in held_reason/match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; vertical reveal strips and string course separating merged/addition masses on the front. Addresses judge's largest discrepancy ("identity/footprint held: Rejected tiny west candidate and huge apartment footprint north; chose 1255 m2 church-complex footprint 34.5 m SE, score 5.5; identity_held, footprint complex.") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003383 First Christian Church
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-6 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: Rejected tiny west candidate and huge apartment footprint north; chose 1255 m2 church-complex footprint 34.5 m SE, score 5.5; identity_held, footprint complex.
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1910 Neo-Classical Revival limestone church complex, western structure three levels rectangular/arched openings, hip/gable roof with raised dome on drum of 16 arched stained-glass windows, portholes, anthemion crown/finial, balustraded pedestal, domed corner cupolas, Corinthian pilasters, east columned portico/pediment and steps in photo. Model: 1. Massing: footprint-rooted 33.9×56.8 m block (u at -90°, front at +v), roof form per nomination/photo. 2. Openings/features: 7 front bays, 5 side bays, 3 floor(s), arch openings, centred entry. 3. Refinement: documented features (dome,cupolas,columns,steps); sign lettering not modelled. Match: score 5.5, dist 34.5 m, area 1254.7 m², candidate name None, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Rejected tiny west candidate and huge apartment footprint north; chose 1255 m2 church-complex footprint 34.5 m SE, score 5.5; identity_held, footprint complex. Anchor = footprint ring ve Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (10 effective win calls, 9 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: Rejected tiny west candidate and huge apartment footprint north; chose 1255 m2 church-complex footprint 34.5 m SE, score 5.5; identity_held, footprint complex.
footprintProblem: complex
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1910 Neo-Classical Revival limestone church complex, western structure three levels rectangular/arched openings, hip/gable roof with raised dome on drum of 16 arched stained-glass windows, portholes, anthemion crown/finial, balustraded pedestal, domed corner cupolas, Corinthian pilasters, east columned Stage-5 fix components: porch_gable, arches, pilaster, reveals (evidence-supported: porch_gable, arches, pilaster, reveals; unsupported/generic: none); triangles 2872->2964, bbox [58.7, 22.0, 34.7]->[59.5, 22.0, 34.7] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
