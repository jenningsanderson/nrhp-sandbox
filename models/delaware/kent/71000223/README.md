---
nrhp_ref: '71000223'
name: Belmont Hall
state: delaware
county: kent
city: Smyrna
address: 1 mi. S of Smyrna on U.S. 13
gers_id: 02de0638-be58-4119-999f-ce4fe8d3206f
overture_version: 2
status: finished
lon: -75.59587942499999
lat: 39.294494650000004
eave_height_m: 8.7
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/71000223.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/71000223.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/71000223
anchor:
  lon: -75.59587942499999
  lat: 39.294494650000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f9aa4b7c24e652c0f8318bf5b2a54340bd8ffef224e652c058e4d70fb1a54340ae8f3d3121e652c07d7e73daaea54340600c9bb720e652c0ac860ecbb0a543408427994121e652c0111e6d1cb1a54340efdd8bd420e652c05d3fb3dab2a54340cf59b09e24e652c020634914b5a54340ed41ad0e25e652c045871b4bb3a54340f9aa4b7c24e652c0f8318bf5b2a54340
  bbox:
  - -75.5960118
  - 39.2943986
  - -75.5957469
  - 39.2945886
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: d7afbbfd-a711-4b89-8432-617b90599456
  judge_agent: f362d1f6-06de-473e-bec6-497970d28e1f
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 71000223 — Belmont Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Georgian brick three-story house facing south, clocked gambrel pediment over five-bay facade, stair tower north to captain's walk, Flemish bond, heavy dentilled cornices, flat arches with key blocks; front 46x21.5 ft; two parallel rear brick wings 18x16 ft, 14 ft apart; 1922 fire renovation added east/west dormers and east portico (Text Sec.7). Photos pp.1,3,5: center pediment/dormer, columned entrance portico, side sunroom/porch, tall end chimneys.

## Match decision

Top candidate chosen: exact name 'Belmont Hall', score 60.2, dist 4.8m, 283.9m2. Outline larger than 46ft front block: includes rear wings + east sunroom lobe, modelled as such; gambrel approximated by steep gable + front pediment dormer.
Chosen GERS 02de0638-be58-4119-999f-ce4fe8d3206f v2, score 60.2, dist 4.8 m,
area 283.9 m2, Overture height 4.917703628540039, name 'Belmont Hall',
evidence ['dist 4.8m', "name-sim 1.00 'Belmont Hall'"]. NRHP point [-75.59569964199994, 39.29452955100004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.59587942499999, 39.294494650000004), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: bays/doors/windows per Section 7 and photos.
3. Materials/refinement: brick palette, trim bands, cornices,
   chimneys/dormers/portico as documented.

Heights: eave 8.7 m, total 12.4 m. Eave 8.7m (3 stories), ridge 11.6, chimneys 12.4; rear wings eave 5.4/ridge 7.8, sunroom 3.4.
Uncertainties: unseen elevations follow documented bay rhythm; inferred
splits and any footprint problems are stated in the match decision and
sculpt.py docstring. Status held pending independent judge.

## Stage 5 fix (judge KJ6 HELD 3.0/3.5/3.0/3.5/3.0=3.2)
Largest discrepancy addressed: plain steep gable + small pediment dormer replaced by a true two-slope gambrel main roof (steep lower slope eave 8.7->break 10.35, shallow upper to ridge 11.6, gambrel-profile end panels) with a wide clocked gambrel pediment on the south long facade (gambrel-profile face u -6.4..2.4, cross-gambrel cheeks to ridge, round clock/pediment window). Related: dark shutters and flat-arch lintels with key blocks on south ground/second-floor windows (Text/photos); captain's walk deck seated on ridge with support posts instead of floating. Regression check: five-bay front rhythm unchanged/regular, silhouette now gambrel+pediment per Photos p.1/3, no other massing changed (rear-wing gap/sunroom left as-is for re-judge). Rendered and viewed. rounds/stage-5.gltf = candidate.

## Judge reviews

# Judge review — 71000223 Belmont Hall (KJ6, independent, did not sculpt)

Final scores: 3.0/3.5/3.0/3.5/3.0 = 3.2
Verdict: HELD
Largest discrepancy: Defining clocked gambrel pediment roof is replaced by a plain steep gable with a small pediment dormer, losing the silhouette in Photos p.1/3.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Three-story five-bay brick front (46 ft class, regular bays, central door) and rear-wing/sunroom split are recognisable, with entrance portico, end chimneys, dormers and captain's walk attempted; but the gambrel form is absent, the captain's walk reads as a floating ridge platform, shutters/flat arches with key blocks are missing, rear wings are asymmetric with an over-wide gap and a large solid east sunroom lobe. Brick texture/palette in sculpt.py is appropriate (render ignores wall texture). Footprint is a merged outline (front block + rear wings + sunroom) split plausibly but not cleanly.
Identity: Confident — exact Overture name 'Belmont Hall', 4.8 m, score 60.2; no wrong-building concern. Regularity check: front bays regular, no regression-type irregular openings; silhouette detail (gambrel/pediment) is the failure.

## Re-judge stage 5 (KR3, separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.5/3.5/3.5/3.0 = 3.5
Verdict: PASS
Largest discrepancy: Rear wings remain asymmetric with an over-wide gap and a large solid east sunroom lobe from the inferred split of the merged footprint.
footprintProblem: merged
Justification: Stage-5 fix verified in render (candidate == stage-5): plain gable replaced by true two-slope gambrel with wide clocked gambrel pediment on south facade and round clock window, per Photos pp.1/3; dark shutters and flat-arch lintels with key blocks added; captain's walk now seated on ridge with supports, not floating. Massing 3.5 — gambrel/pediment silhouette restored, 3-storey 5-bay block correct; rear-wing/sunroom split still approximate and pediment cheeks read cluttered in render. Openings 3.5 — five-bay front regular, no regression/irregular windows. Features 3.5 — columned entrance portico, end chimneys, dormers, captain's walk; clock disc small. Materials 3.5 — brick palette/texture and dark roof appropriate. Footprint 3.0 — merged outline (front block + rear wings + sunroom) split plausibly, exact-name match. Identity: confident, exact Overture name 'Belmont Hall', 4.8 m; no wrong-building concern.
