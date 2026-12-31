---
nrhp_ref: '92001817'
name: San Jose Church
state: new-mexico
county: dona_ana
city: La Mesa
address: 317 Josephine St.
gers_id: 7ccdda12-6cfd-4da9-8116-dffc3cb6382f
overture_version: 2
status: finished
held_reason: null
lon: -106.70503113
lat: 32.12319351
eave_height_m: 6.2
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001817.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001817.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001817
sculpt: sculpt.py
anchor:
  lon: -106.70503113
  lat: 32.12319351
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000061b0766f20ad5ac01ef8bdf2c50f4040ddb7b5e020ad5ac08fb39f7bc50f4040e4045c4620ad5ac0b40584d6c30f40401932c3eb1fad5ac066964e35c40f40400f03a7881dad5ac046d84baebd0f4040510f762f1cad5ac06f23af18bf0f40405c3e92921ead5ac08fe1b19fc50f40402c47c8401ead5ac0dc3642f5c50f404026fa21db1ead5ac04ca4349bc70f4040737dc4541fad5ac05924dc1ac70f40404f8d3cb51fad5ac0e7204322c80f40403dc0eecf20ad5ac0acf424fac60f404061b0766f20ad5ac01ef8bdf2c50f4040
  bbox:
  - -106.7051317
  - 32.1229761
  - -106.7048453
  - 32.1232951
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 2a2812ba-3a6b-42e1-bfa2-c7b3bb585892
  judge_agent: f2198610-7019-42e6-9d14-ef06768bc307
  fix_agent: 090e4848-102f-4907-8e46-3155c9a68ec1
  rejudge_agent: 6f7ec4dd-28ed-4c53-a4c1-787a5a17e4fb
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001817 — San Jose Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence

NPS nomination Section 7 + Photos PDF viewed (facade/tower, distant views). 1868-77 small cruciform adobe church, light brown stucco, pitched metal roof over original flat roof, curvilinear gable main facade facing southeast, square bell tower on west side of facade with open-arched belfry, round dome and cross (reconstructed 1992), arched brick-faced openings, double entrance doors with choir window above, three long arched windows each nave side, transept walls blank with triangular gables, sacristy/rear additions; nave about 90x21x19 ft, transept 36.5 ft wide.

Nomination availability: Text PDF and Photos PDF both digitized and read/viewed.

## Match decision

Score 57.9, dist 1.4 m, name-sim 0.77 'San Jose Catholic Church', 349.2 m2, long axis NW-SE facing southeast as nomination. Accepted.
Chosen primary GERS `7ccdda12-6cfd-4da9-8116-dffc3cb6382f` v2, area 349.2 m²,
sources ['OpenStreetMap', 'Microsoft ML Buildings']. Anchor = primary footprint ring vertex-mean
(-106.70503113, 32.12319351), never the NRHP point (-106.70507899799998, 32.123156954000024).

Identity concerns: strong (name similarity, distance, orientation).

Footprint problem: cruciform outline modelled as nave+transept+rear masses; bell tower merged at facade corner, modelled explicitly.

## Model / stages / palette / heights

Frame: u SE at -58deg along nave (facade u=25.6, rear u=-11.0), v NE; transept u[-7.0,-0.3] v[-6.8,6.8], bell tower southwest side of facade.

1. Massing: footprint-rooted masses and roof form per nomination (stage 1).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos (stage 2).
3. Refinement: bands/cornices, chimneys, porches/steps, signs/crosses as
   documented; lettering not modelled (stage 3).

Heights eave 6.2 m / total 10.8 m. Eave 6.2 m (19 ft nave height), ridge 8.2 m, total 10.8 m at tower dome/cross; Overture height 3.83 m rejected as ML underestimate.
Gaps/inference: curvilinear gable approximated by stepped blocks; dome as cone.
Mapillary not used — NPS nomination text/photos were the evidence base.

## Judge reviews

# Independent judge — dona_ana 92001817 San Jose Church

Judge did not sculpt this model. Rendered candidate.gltf in 4 azimuths + top view (judge-nm6/92001817-sheet.jpg, 92001817-render.png) and compared with nomination Section 7 text (cache-nm6/92001817-Text.txt) and nomination photos/plans actually viewed (cache-nm6/contact/92001817-sheet.jpg; where Photos PDF not digitized, Text-PDF images/photo log). Match/identity evidence in README scrutinised, not taken on trust.

Final scores: 3.5/3/3.5/3.5/4 = 3.50
Verdict: PASS
Largest discrepancy: Curvilinear gable facade approximated by stepped/flat blocks and only ~2 long arched nave windows per side vs three.
footprintProblem: merged

## Evidence critique
Cruciform adobe mass, pitched metal roof, square bell tower with dome/cross and orientation match photos; identity strong. Borderline pass; transept/sacristy merged in outline.
- Massing/roof 3.5: checked against photo viewpoint in 4-view render, not only isometric; flat/parapet/mansard/barrel roofs rendered as hips/pyramids/slabs penalised.
- Openings/bays 3: bay rhythm, grouped/banked windows and regularity checked; sparse, singleton, floating or irregular openings penalised.
- Features 3.5: signage, towers/spires/domes, porches/portals, chimneys/dormers, ornament checked as silhouette details; token slabs/blocks penalised.
- Materials/color 3.5: generic beige penalised where Sec.7/photos specify red/yellow/brown brick, sandstone, white stucco, tile or painted signage.
- Footprint fit 4: outline vs nomination dimensions/plan and match evidence; merged additions, split complexes and provisional identities flagged above.

## Regression/detail checks
- No prior judged round supplied, so no round-to-round regression can be verified; checked instead for complexity without evidence, irregular overlapping openings, and silhouette-detail substitution (spire vs pyramid, sign vs slab, dome vs cone).
- Detail pass: window regularity, sign/ornament, chimneys/dormers/towers compared with Sec.7 + photos; failures are in Largest discrepancy/critique above.
- Pass bar mean>=3.5, none<3, footprint>=3: met.
