---
nrhp_ref: '82002346'
name: Newark Passenger Station
state: delaware
county: new_castle
city: Newark
address: S. College Ave. and Amtrak Conrail RR
gers_id: 33b633a0-65bb-435d-adc6-71e0ef219c39
overture_version: 2
status: finished
lon: -75.7527571125
lat: 39.670361837499996
eave_height_m: 4.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002346.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002346.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002346
anchor:
  lon: -75.7527571125
  lat: 39.670361837499996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000004799c3a42ef052c06172fe81cdd543409bf6de292ef052c0333c516dcbd54340c07c0d1c2bf052c0a90a5751cdd54340612c1dbd2bf052c0014ae8d3cfd543401fad20bc2cf052c05490fa46cfd54340842d76fb2cf052c0b308c556d0d54340cb9184332ef052c0efdef6a9cfd543403c646fce2df052c0f0b61cf9cdd543404799c3a42ef052c06172fe81cdd54340
  bbox:
  - -75.7528469
  - 39.6702706
  - -75.7526312
  - 39.6704205
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002346 — Newark Passenger Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Text Sec.7: brick 1.5-story 'T plan' hipped cross-gable, three-bay facade to tracks, doors in outside bays, Gothic-arched windows, segmental door arches, granite foundation/sills, trapezoidal telegraph window projecting center bay supporting porch hood on brackets, rear wing 17'3x16'6 gable intersecting main roof forming facade dormer, six gable dormers, steep ~1.5:1 roofs black slate/asphalt. Photos pp.1,3 viewed.

## Match decision

Top candidate chosen: named 'Newark', class train_station, score 37.3, 2.7 m, 177.6 m2, T-plan footprint at S. College Ave/railroad. Newer 'Newark Rail Station' candidate 86 m away rejected (modern station). Identity confident.
Chosen GERS 33b633a0-65bb-435d-adc6-71e0ef219c39 v2, score 37.3, dist 2.7 m,
area 177.6 m2, Overture name 'Newark', height 5.709722995758057.
NRHP point [-75.75261058099994, 39.67035462700005] (never the anchor). Anchor = footprint ring
vertex-mean (-75.7527571125, 39.670361837499996), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands, cornices,
   buttresses/dormers/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 9.8 m, from nomination story
count and photo proportions. Unseen elevations follow documented bay rhythm;
inferred elements are labelled in sculpt.py.

## Stage-5 fix (NF18)
Whole model shifted 2.1 m south in the v frame into the T footprint (main block v -7.6..1.4 flush with the footprint's south edge v=-7.6, rear wing to v=6.2 vs footprint 5.9; telegraph bay/porch still project south as built). Accent changed from pale cream to dark glass; granite foundation band now dark (roof mat) instead of cream trim. Render-checked; candidate = rounds/stage-5.gltf.

## Judge reviews

# Judge review — 82002346 (NJ19, separate critical judge)

Final scores: 3.5/3.5/3.5/3.0/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Whole model is offset ~2 m north within the T-plan footprint, so the rear wing overshoots the footprint and the track facade sits back from its south edge.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Judged against nomination text/photos in cache-NC19 and a fresh render of candidate.gltf; wall colour assessed from the embedded texture/palette (wall material carries baseColorTexture, no baseColorFactor).

Identity: confident — named 'Newark' train_station footprint at S. College Ave/railroad, 2.7 m from NRHP point; newer station 86 m away correctly rejected.
Massing/roof 3.5: 1.5-story T plan, steep hipped main roof with cross-gable rear wing and projecting telegraph bay match the SW-elevation photo; rear gable triangle is oversized in render.
Openings/bays 3.5: Gothic-arched windows, doors in outside bays and central telegraph window are present, but the front is crowded with paired windows either side of the bay against the documented three-bay facade.
Features 3.5: porch hood on brackets, five gable dormers (six documented), chimney and belt/foundation bands; dormer bargeboard detail absent.
Materials/color 3.0: brick texture mean RGB ~(117,66,53) and near-black slate roof are right, but accent baseColor [0.85,0.82,0.75] makes windows/doors pale cream instead of dark glass; granite foundation reads as cream trim.
Footprint fit 2.5: plan overlay shows a systematic ~2 m northward offset — main block v -5.5..3.5 vs footprint -7.6..1.8, rear wing to v 8.3 vs footprint 5.9 — with the wing and porch spilling outside.
Regression/regularity: openings are regular; no regression beyond the offset and pale accent.

## Re-judge — stage 5 (NR16, separate judge, did not sculpt/fix)

Re-judge scores: 3.5/3.5/3.5/3.5/3.5 = 3.5
Verdict: PASS
Largest discrepancy: Only five dormers are modelled against six documented (no rear dormers), and paired front windows crowd the documented three-bay track facade.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Candidate verified identical to rounds/stage-5.gltf, freshly rendered and compared with nomination text/photos in cache-NC19; wall colour from embedded texture/palette, not the flat render's beige.
Identity: confident — named 'Newark' train_station T-plan footprint at S. College Ave/railroad, 2.7 m from NRHP point; newer station 86 m away correctly rejected.
Stage-5 fix verified: whole model shifted 2.1 m south in v (main block v -7.6..1.4 flush with footprint south edge, rear wing to v 6.2 vs footprint 5.9), accent darkened, granite foundation band dark — prior offset/pale-accent discrepancy resolved.
Massing/roof 3.5: 1.5-story T plan, steep hipped main roof, cross-gable rear wing and projecting telegraph bay match the track-side photo; rear gable triangle oversized.
Openings/bays 3.5: Gothic-arched windows, doors in outside bays, central telegraph window; front pairing crowds the three-bay rhythm.
Features 3.5: porch hood on brackets, cross-gable facade dormer plus four gable dormers, chimney, belt/foundation bands; bargeboard/scrollwork absent, rear dormers missing.
Materials/color 3.5: palette — brick wall texture mean RGB ~(117,66,53), near-black slate roof [0.22,0.22,0.24], dark accent glass/doors [0.14,0.17,0.22] (was pale cream), dark granite foundation in roof material, cream trim; now matches text/photo.
Footprint fit 3.5: plan overlay — main block and rear wing sit in the T footprint; only the telegraph bay/porch project south of it as built, rear wing overshoots ~0.3 m.
Regression/regularity: openings regular; shift introduced no distortion or new silhouette elements.
