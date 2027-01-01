---
nrhp_ref: '84003164'
name: First Baptist Church
state: oklahoma
county: muskogee
city: Muskogee
address: 6th and Denison Sts.
gers_id: 350e4378-d4d4-4547-a57d-28c28bf306b9
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting independent judge; identity_held: nearest 7.5m assumptive'
lon: -95.3743885
lat: 35.75285275
eave_height_m: 5.5
total_height_m: 9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003164.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003164.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003164
sculpt: sculpt.py
anchor:
  lon: -95.3743885
  lat: 35.75285275
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000124e0b5ef4d757c0c972124a5fe04140d5e76a2bf6d757c0f8c264aa60e04140bd715298f7d757c072c3efa65be04140f9d7f2caf5d757c013ef004f5ae04140124e0b5ef4d757c0c972124a5fe04140
  bbox:
  - -95.374487
  - 35.752756
  - -95.37429
  - 35.75295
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
    7.5m assumptive'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003164 — First Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF fetched cache-ok7-0)

1.5-story over raised basement red-brick church, square plan gabled+cross-gable roof, north facade two crenellated towers (NW three-story, NE two-story), round-arched entryways double doors transoms, brick stair enclosures with pilasters.
Evidence quality: nomination Text read for all; Photos PDF fetched sequentially;
photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans
whose extraction timed out under shared CPU — those models are text-dominant and
labelled as such here, not claimed photo-reviewed. Mapillary not used.

## Match decision

Chosen GERS `350e4378-d4d4-4547-a57d-28c28bf306b9` v4, score 32.5, dist 7.5 m,
area 204 m², name None, sources Microsoft ML Buildings.
identity_held: nearest 7.5m assumptive
Anchor = footprint ring vertex-mean (-95.37438850, 35.75285275), never the NRHP point
(-95.37420852599996, 35.75289670700005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 10.9×18.7 m block on footprint axes (u at 155.2°, front +v),
   cross roof, eave 5.5 m / total 9 m.
2. Openings/features: 4 front / 6 side bays over 1 floor band(s); tower2_cren,steps.
3. Refinement: brick wall palette [0.56, 0.3, 0.24, 1], roof [0.38, 0.34, 0.32, 1], water table, bands;
   lettering/signage text not modelled.

Gaps/inference flagged in held_reason/match decision; unseen elevations follow
documented rhythm. Heights from nomination stories/dimensions + proportion.

5. Judge fix (stage 5): tower/belfry arched opening and pyramidal cap centred on front; sill band and central arched opening aligned on front face; pilaster/buttress strips at front corners and centre. Addresses judge's largest discrepancy ("identity/footprint held: nearest 7.5m assumptive") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 84003164 First Baptist Church
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-0 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 7.5m assumptive
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: 1.5-story over raised basement red-brick church, square plan gabled+cross-gable roof, north facade two crenellated towers (NW three-story, NE two-story), round-arched entryways double doors transoms, brick stair enclosures with pilasters. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; photo sheets rendered/viewed for early refs, remaining photo PDFs are large scans whose extraction t Model: 1. Massing: footprint-rooted 10.9×18.7 m block on footprint axes (u at 155.2°, front +v), cross roof, eave 5.5 m / total 9 m. 2. Openings/features: 4 front / 6 side bays over 1 floor band(s); tower2_cren,steps. 3. Refinement: brick wall palette [0.56, 0.3, 0.24, 1], roof [0.38, 0.34, 0.32, 1], water table, bands; lette Match: score 32.5, dist 7.5 m, area 204 m², name None, sources Microsoft ML Buildings. identity_held: nearest 7.5m assumptive Anchor = footprint ring vertex-mean (-95.37438850, 35.75285275), never the NRHP point (-95.37420852599996, 35.75289670700005). Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (6 effective win calls, 4 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/4/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: nearest 7.5m assumptive
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: 1.5-story over raised basement red-brick church, square plan gabled+cross-gable roof, north facade two crenellated towers (NW three-story, NE two-story), round-arched entryways double doors transoms, brick stair enclosures with pilasters. Evidence quality: nomination Text read for all; Photos PDF fetched sequentially; Stage-5 fix components: tower, arch, pilaster (evidence-supported: tower, arch, pilaster; unsupported/generic: none); triangles 568->652, bbox [18.7, 9, 22.8]->[18.7, 9, 22.8] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
