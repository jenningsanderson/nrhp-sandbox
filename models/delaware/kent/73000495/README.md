---
nrhp_ref: '73000495'
name: Cooper House
state: delaware
county: kent
city: Kenton
address: DE 300
gers_id: f4be2153-fabd-4032-b389-7f9cf922559e
overture_version: 2
status: held
lon: -75.66342393333333
lat: 39.227936050000004
eave_height_m: 6.0
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000495.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000495.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000495
anchor:
  lon: -75.66342393333333
  lat: 39.227936050000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001df3f05476ea52c0880fecf82f9d43405e8022bb77ea52c05fc4888e2e9d4340b29e5a7d75ea52c0326c393c299d43402aaa7ea573ea52c0023e89192b9d4340dc37adca74ea52c08f62cad12d9d4340239f573c75ea52c0541c075e2d9d43401df3f05476ea52c0880fecf82f9d4340
  bbox:
  - -75.6635578
  - 39.2278209
  - -75.6633085
  - 39.2280265
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: f3804ca2-0170-4b09-a59d-9a4747e89fc5
  judge_agent: f362d1f6-06de-473e-bec6-497970d28e1f
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000495 — Cooper House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Sec.7 + Photos pp.1,3,5,7. 'three-bay, side-hall house with a south frontage... completely stuccoed, and a bracketed cornice has been added... well-detailed portal... east and west gable ends receive fenestration at the attic and on the first floor... rear, or north, facade is partially obscured by a shed addition and a frame wing... two-story rear wing'. Photo p.1 stucco main block, shuttered windows, gable-end window each floor; pp.3,5 white frame wing with gable porch.

## Match decision

Top candidate accepted: exact Overture name 'Cooper House', score 58.1, dist 6.9 m, 220.0 m2 L-footprint. Footprint is merged/simplified (main+frame wing+shed in one L, larger than the documented blocks); modelled footprint-faithfully as stucco main block at the SE (+u) end, white frame wing along -u, rear shed strip on +v. Wing arrangement within the merged outline is inferred - flagged uncertain.
Chosen GERS f4be2153-fabd-4032-b389-7f9cf922559e v2, score 58.1, dist 6.9 m,
area 220.0 m2, Overture height 3.8482248783111572, name 'Cooper House',
evidence ['dist 6.9m', "name-sim 1.00 'Cooper House'"]. NRHP point [-75.66325959399995, 39.227932974000055] (never the anchor).
Anchor = footprint ring vertex-mean (-75.66342393333333, 39.227936050000004), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   cornices/buttresses/chimneys/dormers/portico as documented.

Heights: eave 6.0 m, total 9.6 m. Main eave 6.0 m, ridge 8.6 m, chimney 9.6 m from Photo p.1 (2 stories + attic gable); frame wing eave 5.2/ridge 7.4 m. Overture height 3.85 m not used.
Unseen elevations follow the documented bay rhythm; inferred divisions are
labelled in the sculpt.py docstring and match decision above.

5. Stage-5 fix (judge HELD 3.0): two-story frame wing moved behind the stucco main block — rear west ell recessed 4.8 m behind the main front plus a rear strip behind the main block, east rear shed only, open deck in the south-west footprint arm — ending the side-by-side long bar. Main depth cut to 7.8 m, stucco darkened warm against white frame, dark shutters and portal surround added from Photos. Render checked: wing reads behind/recessed, main-front bays regular, silhouette no longer one bar.

## Judge reviews

# Judge review — 73000495 Cooper House (KJ6, independent, did not sculpt)

Final scores: 2.5/3.5/3.0/3.5/2.5 = 3.0
Verdict: HELD
Largest discrepancy: Two-story rear frame wing is modelled as a side-by-side continuation of the main front, forming one long bar, instead of a wing behind the stucco main block as in Photos pp.1/3/5 and Text Sec.7.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Stucco three-bay side-hall main block, gable-end fenestration including attic, bracketed cornice, white frame wing with gable porch and chimneys are recognisable in isolation, and main-front bays are regular. But the merged L footprint decomposition misplaces the wing and shed (full-width rear shed strip, wing same 8.8 m depth as main), stucco and white frame read almost identically, and shutters/portal detail are missing.
Identity: Confident as a building — exact Overture name 'Cooper House', 6.9 m, score 58.1 — but internal arrangement within the merged footprint is wrong/uncertain. Regularity check: openings regular; silhouette fails on wing placement, not detail invention.

## Re-judge stage 5 (KR4, independent, did not sculpt/fix)
Re-judge scores: 3.0/3.5/3.5/3.5/3.0 = 3.3
Verdict: HELD
Largest discrepancy: Frame wing is split into a narrow west ell plus rear strip fronted by a large invented open deck in the south-west footprint arm, instead of the single substantial two-story rear frame block with shed addition in Photos pp.1/3/5.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit. Stage-5 fix verified in candidate (=stage-5.gltf) render vs stage-3 and Photos pp.1/3/5 + Text Sec.7: wing no longer forms a side-by-side long bar with the stucco main block — it is recessed behind it, main depth cut to 7.8 m, east rear shed only, stucco darkened warm against white frame, dark shutters and portal surround added, gable porch retained. No fenestration regression; main-front three bays and gable-end attic/floor windows regular. But the wing decomposition within the merged L footprint is still invented (4.0 m-deep ell, wrap-around rear strip, deck filling the SW arm where no deck is documented), so massing and footprint fit stay at the bar's floor and the mean misses 3.5. Identity confident as a building: exact Overture name 'Cooper House'; internal arrangement is the problem.
