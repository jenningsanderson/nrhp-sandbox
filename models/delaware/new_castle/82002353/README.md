---
nrhp_ref: '82002353'
name: Old St. Paul's Methodist Episcopal Church
state: delaware
county: new_castle
city: Odessa
address: High St.
gers_id: 7d925411-6325-438f-96a9-f7e32420e3b8
overture_version: 2
status: finished
lon: -75.66049675
lat: 39.457411525
eave_height_m: 8.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002353.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002353.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002353
anchor:
  lon: -75.66049675
  lat: 39.457411525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000083a9c18f45ea52c0c8e0720690ba4340c34a60ce47ea52c03c6645798bba434048043e9a45ea52c05b71bbe188ba4340b464445843ea52c023a875768dba434083a9c18f45ea52c0c8e0720690ba4340
  bbox:
  - -75.6606327
  - 39.4573023
  - -75.6603604
  - 39.4575203
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002353 — Old St. Paul's Methodist Episcopal Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Text Sec.7: two-story 45x65 ft brick Greek Revival (Samuel Sloan), smooth pressed-brick facade, 3x4 bay rectangular form with apse, low-pitched gable roof with full pedimented returns, trabeated doors/windows, elongated windows north/east/west, leaded/stained casements. Photo p.1 viewed: pedimented front, pilasters, central trabeated door with entablature, tall diamond-leaded windows over panels.

## Match decision

Top candidate chosen: exact name, score 50, 74.7 m from NRHP point (point offset), 283.4 m2; footprint 19.3x14.4 m matches nomination 65x45 ft. Newer Saint Paul's UMC 144 m away rejected. Identity confident.
Chosen GERS 7d925411-6325-438f-96a9-f7e32420e3b8 v2, score 50.0, dist 74.7 m,
area 283.4 m2, Overture name "Old St. Paul's Methodist Episcopal Church", height 6.384052276611328.
NRHP point [-75.65965328399994, 39.45705534800004] (never the anchor). Anchor = footprint ring
vertex-mean (-75.66049675, 39.457411525), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands, cornices,
   buttresses/dormers/chimneys as documented; lettering not modelled.

Heights: eave 8.0 m, total 11.2 m, from nomination story
count and photo proportions. Unseen elevations follow documented bay rhythm;
inferred elements are labelled in sculpt.py.

## Stage 5 fix (NF19)
Re-derived ANG from footprint ring: long sides at 52.52/52.53 deg, so ANG=-53 -> 52.5, long axis NE-SW. Main block u -8.15..9.55, v -7.15..7.15 with apse u -9.65..-8.15 at SW rear, all inside the 19.4x14.5 m ring (front NE/High St); side bays re-spaced regularly on the shortened main block. Windows now dark leaded glass (roof material) with pale door/panels retained per photo; unverified chimney removed; ridge lowered 11.0 -> 10.4 m for the low-pitched pediment. candidate.gltf = rounds/stage-5.gltf (cmp verified), rendered and viewed.

## Judge reviews

# Judge review — 82002353 (NJ19, separate critical judge)

Final scores: 3.0/3.5/3.0/3.0/2.0 = 2.9
Verdict: HELD
Largest discrepancy: Model axes are rotated far off the footprint — its long axis runs across the footprint rectangle, spilling outside at both ends (ANG=-53 does not align with the ring).
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Judged against nomination text/photos in cache-NC19 and a fresh render of candidate.gltf; wall colour assessed from the embedded texture/palette (wall material carries baseColorTexture, no baseColorFactor).

Identity: confident as a match — exact-name footprint, 19.3x14.4 m against the nomination's 65x45 ft, newer Saint Paul's UMC correctly rejected; the defect is model orientation, not identity.
Massing/roof 3.0: two-story Greek Revival block with pedimented gable front and rear apse box is the right form, but the roof pitch (8.0 to 11.0 m) is steeper than the low-pitched pediment in the front photo and a chimney is added without photographic evidence.
Openings/bays 3.5: central trabeated door flanked by two tall front windows and four elongated side windows match the 3x4-bay description; diamond-leaded casements simplified.
Features 3.0: front pilasters, entablature band, door entablature and steps present; pilaster capitals and full pedimented returns are only suggested.
Materials/color 3.0: brick texture mean RGB ~(127,76,61) and dark roof are right, but accent baseColor [0.82,0.80,0.72] renders all windows pale cream — right for the white door/panels, wrong for leaded glass.
Footprint fit 2.0: footprint ring in model uv coords is a 19.3x14.5 m rectangle rotated ~75 degrees to the model's long axis; plan overlay shows the model crossing the footprint and spilling outside NW and SE. Re-derive ANG from the ring (long axis) and re-place front/apse.
Regression/regularity: openings regular; silhouette defect is the unverified chimney plus the rotation.

## Re-judge — stage 5 (NR16, separate judge, did not sculpt/fix)

Re-judge scores: 3.5/3.5/3.0/3.5/4.0 = 3.5
Verdict: PASS
Largest discrepancy: Apse is a rectangular box rather than a rounded apse, and pilaster capitals/full pedimented returns are only suggested.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Candidate verified identical to rounds/stage-5.gltf, freshly rendered and compared with nomination text/photos in cache-NC19; wall colour from embedded texture/palette, not the flat render's beige.
Identity: confident — exact-name footprint, 19.3x14.4 m against the nomination's 65x45 ft; newer Saint Paul's UMC correctly rejected. Prior defect was model orientation, not identity.
Stage-5 fix verified: ANG re-derived from the footprint ring (-53 -> 52.5, long axis NE-SW, front NE/High St, apse SW rear), windows dark leaded glass with pale door/panels retained, unverified chimney removed, ridge lowered 11.0 -> 10.4 m — prior rotation/pale-window discrepancy resolved.
Massing/roof 3.5: two-story Greek Revival block, low-pitched pedimented gable front and rear apse volume match the front photo; apse form simplified.
Openings/bays 3.5: central trabeated door flanked by two tall front windows, four elongated side windows each side (3x4 bays), apse window; diamond-leaded casements simplified to dark glass.
Features 3.0: front pilasters, entablature band, door entablature, pale window panels, steps; capitals and pedimented returns only suggested, tympanum plain.
Materials/color 3.5: palette — brick wall texture mean RGB ~(127,76,62), near-black roof/leaded glass [0.16,0.17,0.19], pale accent door [0.82,0.80,0.72], cream trim [0.88,0.83,0.72] panels/entablature; glass-vs-pale-door separation now correct per photo.
Footprint fit 4.0: plan overlay — model aligned with and inside the 19.4x14.5 m ring (main block u -8.15..9.55, v -7.15..7.15, apse to u -9.65); only front steps/pilasters spill <1 m at the NE front.
Regression/regularity: side bays re-spaced regularly on the shortened block, chimney removal correct; no regression from stage 3.
