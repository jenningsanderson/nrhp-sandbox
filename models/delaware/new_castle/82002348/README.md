---
nrhp_ref: '82002348'
name: Old Newark Comprehensive School
state: delaware
county: new_castle
city: Newark
address: 83 E. Main St.
gers_id: 6c790247-509b-41e3-b57c-d33092727e17
overture_version: 2
status: held
lon: -75.7499404846154
lat: 39.682704099999995
eave_height_m: 8.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002348.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002348.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002348
anchor:
  lon: -75.7499404846154
  lat: 39.682704099999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b0000000c97b091ffef52c0097316516ed74340db65643502f052c057e24bf26dd7434046a68d3402f052c0c47cd4ba68d743403b2982ee01f052c0e8c880a268d74340f36217fb01f052c0a3fa18bd64d74340bd079e3102f052c0797b6bbb64d74340bd4cb96702f052c054347b455cd7434039d8f6d104f052c0361bd0775cd743408ced5ae704f052c01ae0826c59d743407c2c7de802f052c0af9f596d59d74340ab26e37302f052c01a564c0059d743409c6ed921feef52c05c8d919158d743406775bc13fdef52c0c19ab97658d743409ce73eeffcef52c012fd35b45cd743403315e291f8ef52c000080e1e5cd743402898d64bf8ef52c0d3e0117063d74340f1c05b7bfaef52c056911b8f63d743402d66df70faef52c03716140665d7434014d9bdcbfbef52c02002582e65d74340262da6e3fbef52c00ef9c2bf63d743409b3d2bc4feef52c0c1898d1e64d7434078955a94feef52c03d2f70d465d7434054a86e2efeef52c05ba43fea65d743405adb6f48feef52c0f4d25e8e68d7434049cf3ea0fdef52c0dc90909268d74340ae7da603feef52c00fd4298f6ed743400c97b091ffef52c0097316516ed74340
  bbox:
  - -75.7502993
  - 39.6823872
  - -75.7495298
  - 39.6830615
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002348 — Old Newark Comprehensive School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Text Sec.7: 'two story, rectangular public building has five bays at the original north front facade', American common bond brick, corbelled belt course between stories, 6/6 segmental sash with shutters both levels, central three-panel double door with molded stone lintel/keystone, corbelled brickwork supporting cornice outlining flat roof; west addition later (not modelled). Photo p.1 viewed: five bays, shutters, flat roof, setback lawn.

## Match decision

REASSIGNED / MERGED: top candidate 3b2dc8e6 is named 'Bank of Newark Building' (102 E. Main, separate NRHP 83001345, north side) and is rejected. The school (83 E. Main, south side) was incorporated into the UD Bookstore complex (2011); no separate Overture footprint exists, so the merged 'UD Bookstore' footprint 6c790247 v2 is used and ONLY the historic five-bay school block is modelled, placed in the footprint's north protrusion fronting E. Main. Exact school extent inside merged footprint is uncertain - footprint problem: merged. Identity of complex confident, sub-footprint provisional.
Chosen GERS 6c790247-509b-41e3-b57c-d33092727e17 v2, score None, dist None m,
area None m2, Overture name 'UD Bookstore', height 6.632634162902832.
NRHP point [-75.74920771899997, 39.68344160200007] (never the anchor). Anchor = footprint ring
vertex-mean (-75.7499404846154, 39.682704099999995), unverified. No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands, cornices,
   buttresses/dormers/chimneys as documented; lettering not modelled.

Heights: eave 8.2 m, total 8.8 m, from nomination story
count and photo proportions. Unseen elevations follow documented bay rhythm;
inferred elements are labelled in sculpt.py.

## Stage 5 fix (NF19)
Frame rotated ANG 0 -> 5.5 deg to align with the north protrusion's front/east edges. Historic block widened/deepened 16x14 m -> 21.4x18.5 m (u -12.6..8.8, v 20.0..38.5), filling the north lobe (u~-13..9.1, v~19..38.8) with all corners inside the merged footprint; exact historic extent inside the merged UD Bookstore footprint remains provisional. Five-bay north facade with central door kept (bay spacing widened with the block), dark louvered shutters added per text/photo, belt course/cornice now corbelled brick (wall material) instead of cream trim, side windows re-spaced for the deeper block. candidate.gltf = rounds/stage-5.gltf (cmp verified), rendered and viewed.

## Judge reviews

# Judge review — 82002348 (NJ19, separate critical judge)

Final scores: 3.5/3.5/3.0/3.5/2.5 = 3.2
Verdict: HELD
Largest discrepancy: Historic block is placed in the correct north protrusion of the merged UD Bookstore footprint but is narrower and shallower than that protrusion, so its exact extent is unverifiable.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Judged against nomination text/photos in cache-NC19 and a fresh render of candidate.gltf; wall colour assessed from the embedded texture/palette (wall material carries baseColorTexture, no baseColorFactor).

Identity: complex confident, sub-footprint provisional — school at 83 E. Main was incorporated into the UD Bookstore (2011) and has no separate Overture footprint; the named 'Bank of Newark Building' top candidate across the street was correctly rejected.
Placement scrutiny: plan overlay confirms the modelled block sits in the footprint's north protrusion fronting E. Main, front wall ~1 m behind the protrusion's north edge and roughly centred east-west — the right lobe and frontage. But at 16 m wide it leaves ~2.5 m gaps each side of the ~22 m protrusion and its south wall (v=24) stops well short of the protrusion's depth, so width/depth are guesses inside a merged footprint.
Massing/roof 3.5: two-story rectangular block, flat roof behind cornice, 8.2 m eave matches photo proportions; near-square 16x14 m plan is deeper than the photo suggests.
Openings/bays 3.5: five north bays on both floors with central door exactly as documented; side windows upper floor only, segmental 6/6 sash rendered as arches, louvered shutters missing.
Features 3.0: corbelled belt course and cornice bands plus entry steps; no shutters, stone lintel/keystone door surround, or west addition (correctly omitted as later).
Materials/color 3.5: brick texture mean RGB ~(127,73,59) right; near-black accent conflates glass and shutters, cream trim cornice where text says corbelled brick.
Footprint fit 2.5: merged footprint (2,537 m2) — placement in the north protrusion is sound but the historic extent inside it cannot be verified.
Regression/regularity: five-bay rhythm is regular and even as documented.

## Re-judge — stage 5 (NR16, separate judge, did not sculpt/fix)

Re-judge scores: 3.5/3.5/3.5/3.5/3.0 = 3.4
Verdict: HELD
Largest discrepancy: Historic block now fills the merged footprint's north lobe by construction (21.4x18.5 m), but its exact extent/depth inside the UD Bookstore footprint remains assumed and unverifiable, with blank lower side walls.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps; pass mean>=3.5, none<3, footprint>=3). Candidate verified identical to rounds/stage-5.gltf, freshly rendered (plus rotated front view) and compared with nomination text/photos in cache-NC19; wall colour from embedded texture/palette, not the flat render's beige.
Identity: complex confident, sub-footprint provisional — school at 83 E. Main incorporated into the UD Bookstore (2011), no separate Overture footprint; named 'Bank of Newark Building' across the street correctly rejected.
Stage-5 fix verified: frame rotated to ANG=5.5 aligning with the north protrusion, block widened/deepened to fill the north lobe, dark louvered shutters added, belt course/cornice now corbelled brick (wall material) instead of cream trim.
Massing/roof 3.5: two-story rectangular block, flat roof behind cornice, 8.2 m eave matches photo proportions; 18.5 m depth is near-square and unevidenced.
Openings/bays 3.5: five north bays on both floors with central door exactly as documented, regular shutter pairs; side windows upper floor only, 6/6 segmental sash rendered as arches.
Features 3.5: shutters, corbelled belt/cornice, entry steps; no molded stone lintel/keystone door surround; later west addition correctly omitted.
Materials/color 3.5: palette — brick wall texture mean RGB ~(127,73,59), dark shutters/roof [0.35,0.33,0.30], near-black accent glass [0.20,0.20,0.20], brick (not cream) belt/cornice; matches text/photo.
Footprint fit 3.0: plan overlay — block fills the north lobe fronting E. Main with corners essentially inside (entry steps spill ~0.8 m north, small SW notch spill), but placement in the right lobe does not verify the historic extent inside a 2,537 m2 merged footprint.
Regression/regularity: five-bay rhythm regular and even; widening kept bay spacing even, no invented elements.
