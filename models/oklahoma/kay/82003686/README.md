---
nrhp_ref: '82003686'
name: Donahoe, Daniel J., House
state: oklahoma
county: kay
city: Ponca City
address: 302 S. 7th St.
gers_id: cfa5f5d5-c521-46fe-81cb-94628c3e227c
overture_version: 4
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held/evidence-held: identity_held: nearest score 29.4
  dist 10.6 area 268; size/road convergence. NPS Text+Photos digitized, Section 7
  read, photos viewed. Craftsman Donahoe House squarish native limestone foundation
  red brick grey mortar stucco/half-timbered gable ends/dormers third story Spanish
  tile roof copper gutters porch columns limestone steps/sills; photo 2.5-story brick
  front gable dormers full porch. Awaiting independent judge.'
lon: -97.0764433
lat: 36.70111397
eave_height_m: 7.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003686.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003686.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003686
sculpt: sculpt.py
anchor:
  lon: -97.0764433
  lat: 36.70111397
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000001b907351e34458c0b17499f5bd5942403f24d7a8e24458c04b395fecbd59424027cbff9ae24458c02629fa8dc0594240dd0c9299e64458c0f1cd80c4c0594240b4a4eda9e64458c01654afb6bd59424061c3d32be54458c0225e8da2bd5942409d7f6033e54458c094d7ef2ebc594240158b845be34458c02364c515bc5942401b907351e34458c0b17499f5bd594240
  bbox:
  - -97.0765786
  - 36.7010524
  - -97.0763309
  - 36.7011953
publishable: false
footprint_problem: none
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
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality
    noted, iteration continues; identity_held/evidence-held: identity_held: nearest
    score 29.4 dist 10.6 area 268; size/road convergence. NPS Text+Photos digitized,
    Section 7 read, photos viewed. Craftsman Donahoe House squarish native limestone
    foundation red brick grey mortar stucco/half-timbered gable ends/dormers third
    story Spanish tile roof copper gutters porch columns limestone steps/sills; photo
    2.5-story brick front gable dormers full porch. Awaiting independent judge.'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003686 — Donahoe, Daniel J., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos digitized, Section 7 read, photos viewed. Craftsman Donahoe House squarish native limestone foundation red brick grey mortar stucco/half-timbered gable ends/dormers third story Spanish tile roof copper gutters porch columns limestone steps/sills; photo 2.5-story brick front gable dormers full porch.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `cfa5f5d5-c521-46fe-81cb-94628c3e227c` v4, score 29.4, dist 10.6 m,
area 268.5 m², sources ['Microsoft ML Buildings']. identity_held: nearest score 29.4 dist 10.6 area 268; size/road convergence.
Anchor = footprint ring vertex-mean (-97.07644330, 36.70111397), never the NRHP point [-97.07622680299994, 36.70123572000006].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-12.03,9.75] v[-6.61,8.6] m on footprint axes
   (u at -1.9°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 7.6 m / total 10.8 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): central entry-porch gable and entablature over existing porch columns; sill band and central arched opening aligned on front face; dormer/gable window on front. Addresses judge's largest discrepancy ("identity/footprint held: evidence-held: identity_held: nearest score 29.4 dist 10.6 area 268; size/road convergence. NPS Text+Photos digitized, Section 7 read, photos viewed. Craftsman Donahoe House squarish native limestone foundation red brick grey mortar stucco/half-timbered gable ends/dormers third story Spanish tile roof copper gutte") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 82003686 Donahoe, Daniel J., House
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held: nearest score 29.4 dist 10.6 area 268; size/road convergence. NPS Text+Photos digitized, Section 7 read, photos viewed. Craftsman Donahoe House squarish native limestone foundation red brick grey mortar stucco/half-timbered gable ends/dormers third story Spanish tile roof copper gutte
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text+Photos digitized, Section 7 read, photos viewed. Craftsman Donahoe House squarish native limestone foundation red brick grey mortar stucco/half-timbered gable ends/dormers third story Spanish tile roof copper gutters porch columns limestone steps/sills; photo 2.5-story brick front gable dormers full porch. Model: 1. Massing: footprint-rooted rect u[-12.03,9.75] v[-6.61,8.6] m on footprint axes (u at -1.9°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 29.4, dist 10.6 m, area 268.5 m², sources ['Microsoft ML Buildings']. identity_held: nearest score 29.4 dist 10.6 area 268; size/road convergence. Anchor = footprint ring vertex-mean (-97.07644330, 36.70111397), never the NRHP point [-97.07622680299994, 36.70123572000006]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (9 effective win calls, 5 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/4/3.5/2.5 = 3.40
Verdict: HELD
Largest discrepancy: identity/footprint held: evidence-held: identity_held: nearest score 29.4 dist 10.6 area 268; size/road convergence. NPS Text+Photos digitized, Section 7 read, photos viewed. Craftsman Donahoe House squarish native limestone foundation red brick grey mortar stucco/half-timbered gable ends/dormers third story Spanish tile roof copper gutte
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text+Photos digitized, Section 7 read, photos viewed. Craftsman Donahoe House squarish native limestone foundation red brick grey mortar stucco/half-timbered gable ends/dormers third story Spanish tile roof copper gutters porch columns limestone steps/sills; photo 2.5-story brick front gable dormers full porch. Stage-5 fix components: porch_gable, arch, dormer (evidence-supported: porch_gable, arch, dormer; unsupported/generic: none); triangles 544->604, bbox [19.8, 11.6, 14.3]->[19.8, 11.6, 15.5] m. Credit given only for: features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited.  silhouette details checked against evidence summary above, lettering not modelled.
