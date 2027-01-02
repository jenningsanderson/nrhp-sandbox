---
nrhp_ref: '76001349'
name: Rehoboth Methodist Church
state: north-carolina
county: washington
city: Skinnersville
address: E of Skinnersville on U.S. 64
gers_id: d6a3269d-7c2f-4b23-a3e2-a399c55af44a
overture_version: 2
status: finished
held_reason: null
lon: -76.52263082
lat: 35.93941562
eave_height_m: 5.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001349.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001349.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001349
  substitute_text: https://sah-archipedia.org:443/buildings/NC-01-187-0036
sculpt: sculpt.py
anchor:
  lon: -76.52263082
  lat: 35.93941562
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000067cb03a2712153c050638c5940f841407da8d9a8732153c0cd6acbca40f84140fa8106f6732153c01cb85e2e3df84140cc4b59e1712153c0b1edfec23cf8414067cb03a2712153c050638c5940f84140
  bbox:
  - -76.5227027
  - 35.9393543
  - -76.5225606
  - 35.9394773
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.1
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.5
  - 3.5
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 766e66f3-59ae-4e73-8970-e506c9c48755 S3
  judge_agent: d681e7be-0eb7-4cf6-890e-73dad5124ae6 J3 independent (did not sculpt)
  fix_agent: 1da322f5-dc01-4fd6-93e5-ade96a44e5e4 F1
  rejudge_agent: 2c4c376b-6c3b-4b53-a257-d0d2d8bc8663 RJ1 independent
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001349 — Rehoboth Methodist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement), `stage-5.gltf` (= candidate, judge fix). Status held: awaiting
independent judge; no judge scores claimed.

## Evidence

NPS PDFs not digitized. Substitute SAH Archipedia detailed description: 1850-53 one-story temple-form Greek Revival frame church facing southwest, weatherboard, pedimented front gable with dentil course, 2 bays wide x 3 deep, pair of double French doors with five-step stairs, two 6/6 windows above, three 16/16 windows each side, low brick piers. No photos viewed.

## Match decision

Named exactly, score 50.7, dist 14.3 m, area 140.5 m2, margin 50.7.
Anchor = footprint ring vertex-mean (-76.52263082, 35.93941562), never the NRHP point
(-76.52272137099999, 35.93960200600003).

## Model / stages / palette / heights

Stage1 temple block + front gable; stage2 paired double doors, upper 6/6, three tall side windows each side; stage3 dentil/cornice band, foundation band, paired steps, pediment vent (inferred).
Heights eave 5.4 m / total 8.0 m (basis in sculpt.py SPEC note).
Gaps/inference flagged in held_reason and above; unseen elevations follow
the documented rhythm. Mapillary not used.

Stage 5 fix (judge J3, 4/5/3/4/2 HELD, largest discrepancy 37 deg rotation):
ANG 135->172.7 deg derived from polygon edges (11.6x12.4 m), front gable end
now facing south per the polygon rather than literal 'southwest'; block
widened 9.6->11.4 m (depth 12.2 m) to fill the footprint; foundation given
brown brick-toned material. Regression vs stage-3: paired doors, upper 6/6
and three tall side windows unchanged and regular; no detail added.
Awaiting re-judge.

## Judge reviews

# Judge review — 76001349 (independent judge J3, tranche-3; not the sculptor)

Scores: 4/5/3/4/2 = 3.6
Verdict: HELD
Largest discrepancy: Model is rotated ~37 degrees off the footprint: ANG 135 (facade NW-SE, front SW) vs footprint rectangle edges at 172/82 degrees (11.6x12.4 m), so the temple block sits diagonally across its own polygon.
footprintProblem: wrong-shape

Order of scores: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass = mean>=3.5, none<3, footprint>=3).

Evidence: NPS PDFs are not-digitized placeholders; judged against README SAH Archipedia substitute description and render. No photos viewed.
Massing/roof 4: one-story temple-form block, front pedimented gable and low foundation match the detailed text; eave/ridge heights inferred and block 9.6x12.4 m is narrower than the 11.6 m footprint width. Openings/bays 5: paired double doors, two 6/6 windows above, and three tall 16/16 windows each side are modelled exactly as documented, regular and well proportioned; only the rear window is invented. Features 3: dentil/cornice band and paired five-step stairs present, but dentils are a plain band and the pediment vent is inferred; no other documented ornament is attempted. Materials/color 4: white weatherboard follows evidence; roof covering/colour inferred grey and foundation renders near-black instead of low brick piers. Footprint fit 2: identity strong (named, score 50.7, area 140.5 m2) and size is close, but rotation above is a placement failure; evidence 'faces southwest' was followed literally over the polygon axes, whereas the footprint implies a south-facing gable end (facade axis ~172 degrees).
Regression/detail check: openings are exemplary in regularity; silhouette is a clean pediment with no spurious spire/dormer, vent is the only invented detail. Fix first: rotate to footprint axis (ANG ~172, front south), widen to footprint, make foundation brick-toned; this is otherwise near pass quality.

## Independent re-judge RJ1 (stage-5; did not sculpt/judge/fix)

Final scores: 4/4.5/3.5/3.5/4.5 = 4.1
Final verdict: PASS
Verdict: PASS
Largest discrepancy: Front gable now faces south on the polygon axis rather than the documented southwest, with no photos to resolve the conflict; pediment vent and roof colour are inferred and the foundation is a solid band, not low brick piers.
footprintProblem: none

Critique (massing/openings/features/materials/footprint): Massing 4 — one-story temple-form block widened to 11.4x12.2 m with front pedimented gable; heights inferred. Openings 4.5 — paired double doors, two 6/6 above, three tall side windows each side exactly as documented and regular; rear window invented. Features 3.5 — dentil/cornice band and paired five-step stairs present; dentils are a plain band run around all elevations and the vent is inferred. Materials 3.5 — white weatherboard follows evidence; foundation now brown-toned rather than near-black, roof colour inferred grey. Footprint 4.5 — frame rotated to 172.7 degrees and block fills the 11.6x12.4 m polygon; named match, score 50.7.
Regression vs stage-3: no regression — openings unchanged and exemplary in regularity, only rotation/widening/foundation tone changed; clean pediment silhouette, no spire/dormer invented. Stage-5 render viewed.
