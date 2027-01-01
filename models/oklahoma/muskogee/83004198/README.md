---
nrhp_ref: '83004198'
name: Fite, F. B., House and Servant's Quarters
state: oklahoma
county: muskogee
city: Muskogee
address: 443 N. 16th St.
gers_id: 29c08dbe-6624-4dac-956b-cac8ceeaeee6
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: point footprint
  43m2 is servant-quarters scale; chose 258m2 tall house footprint NE'
lon: -95.38590729
lat: 35.75828271
eave_height_m: 8
total_height_m: 11
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004198.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004198.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004198
sculpt: sculpt.py
anchor:
  lon: -95.38590729
  lat: 35.75828271
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000009f4b8281b1d857c0e00b38f00fe14140164ed2fcb1d857c051ad742d10e14140db3521adb1d857c0449d5ece11e14140eb3b1ae2b3d857c0c78fe7e912e14140620dbcffb4d857c0417c050e0de1414010b97427b3d857c0b8b29f200ce14140feda55a3b2d857c0f2d885d50ee141409386bfcbb1d857c0f34e4f690ee141409f4b8281b1d857c0e00b38f00fe14140
  bbox:
  - -95.3860473
  - 35.7581826
  - -95.3858341
  - 35.7583897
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
    noted, iteration continues; awaiting independent judge; identity_held: point footprint
    43m2 is servant-quarters scale; chose 258m2 tall house footprint NE'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83004198 — Fite, F. B., House and Servant's Quarters

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1906 2.5-story limestone coursed ashlar house ~45x95ft excl garage/stables, gently pitched hipped red-tile roof, eight 1/1 windows front each floor, balconied entry porch, pedimented portico six unfluted colossal columns voluted capitals, six hipped dormers, two limestone chimneys corbelled caps, enclosed porches/stables/porte-cochere. Servant quarters separate not modelled.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `29c08dbe-6624-4dac-956b-cac8ceeaeee6` v4, score 25.2, dist 14.8 m,
area 258 m², name None, sources Microsoft ML Buildings.
identity_held: point footprint 43m2 is servant-quarters scale; chose 258m2 tall house footprint NE
Anchor = footprint ring vertex-mean (-95.38590729, 35.75828271), never the NRHP point
(-95.38619797399997, 35.75815802000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16×26 m block on footprint axes (u at 147.7°, front +v),
   hip roof, eave 8 m / total 11 m.
2. Openings/features: 8 front / 4 side bays over 2 floor band(s); portico6,dormer6,chimney2,porch_balcony.
3. Refinement: stone wall palette [0.8, 0.76, 0.66, 1], roof [0.62, 0.3, 0.24, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; service/garage bay door with header on front; dormer/gable window on front. Addresses judge's largest discrepancy ("identity/footprint held: point footprint 43m2 is servant-quarters scale; chose 258m2 tall house footprint NE") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 83004198 Fite, F. B., House and Servant's Quarters
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: point footprint 43m2 is servant-quarters scale; chose 258m2 tall house footprint NE
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1906 2.5-story limestone coursed ashlar house ~45x95ft excl garage/stables, gently pitched hipped red-tile roof, eight 1/1 windows front each floor, balconied entry porch, pedimented portico six unfluted colossal columns voluted capitals, six hipped dormers, two limestone chimneys corbelled caps, enclosed porches/stables/porte-cochere. Servant quarters separate not modelled. Evidence quality: nomination Text read for Model: 1. Massing: footprint-rooted 16×26 m block on footprint axes (u at 147.7°, front +v), hip roof, eave 8 m / total 11 m. 2. Openings/features: 8 front / 4 side bays over 2 floor band(s); portico6,dormer6,chimney2,porch_balcony. 3. Refinement: stone wall palette [0.8, 0.76, 0.66, 1], roof [0.62, 0.3, 0.24, 1], water table Match: score 25.2, dist 14.8 m, area 258 m², name None, sources Microsoft ML Buildings. identity_held: point footprint 43m2 is servant-quarters scale; chose 258m2 tall house footprint NE Anchor = footprint ring vertex-mean (-95.38590729, 35.75828271), never the NRHP point (-95.38619797399997, 35.7581580200 Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (5 effective win calls, 11 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: point footprint 43m2 is servant-quarters scale; chose 258m2 tall house footprint NE
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1906 2.5-story limestone coursed ashlar house ~45x95ft excl garage/stables, gently pitched hipped red-tile roof, eight 1/1 windows front each floor, balconied entry porch, pedimented portico six unfluted colossal columns voluted capitals, six hipped dormers, two limestone chimneys corbelled caps, enclosed Stage-5 fix components: porch_gable, service, dormer (evidence-supported: porch_gable, service, dormer; unsupported/generic: none); triangles 1480->1536, bbox [28.6, 11.6, 33.1]->[28.6, 11.6, 33.1] m. Credit given only for: none. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
