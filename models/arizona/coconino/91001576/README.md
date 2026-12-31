---
nrhp_ref: '91001576'
name: First Baptist Church
state: arizona
county: coconino
city: Flagstaff
address: 123 S. Beaver St.
gers_id: 124d3e87-7407-4ab0-8f75-4981d3991e70
overture_version: 3
status: finished
held_reason: null
lon: -111.65154363
lat: 35.19536397
eave_height_m: 4.6
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001576.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001576.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001576
sculpt: sculpt.py
anchor:
  lon: -111.65154363
  lat: 35.19536397
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000044087e0ab6e95bc073405c83089941403dfd56a1b7e95bc00b4c5de800994140b16ebc3bb2e95bc0c08c73e5fd984140f806150bb2e95bc03619faccfe9841407cd1c375b1e95bc013431779fe98414099d36531b1e95bc03c6068bfff98414058ca32c4b1e95bc0a1f7c6100099414052691f86b1e95bc070e3bb3901994140eb2411d0b3e95bc02ec0e38002994140c2604898b3e95bc0e63bf889039941403ac89008b2e95bc0402bd5aa02994140769ec25bb1e95bc0800ef3e50599414044087e0ab6e95bc073405c8308994140
  bbox:
  - -111.6518329
  - 35.1952483
  - -111.65144
  - 35.1955723
publishable: true
footprint_problem: complex
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 91001576 — First Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (text+photos)

Section 7 + photo viewed: First Baptist Church 1939-40 Gothic Revival, uncoursed malpais boulders, Moenkopi red sandstone trim, steeply gabled shingle roof 40 ft crest, wooden slatted steeple +10 ft with bell, buttresses, pointed-arch entry pine door, amber steel casement/sash windows, long axis E-W entrance east, original 70x39 ft, 1949 north annex doubling area matching style/materials with later dormer/skylights, small west cinder-block addition.

## Match decision

Chosen GERS `124d3e87-7407-4ab0-8f75-4981d3991e70` v3, score 38.4, dist 1.6 m,
area 776.6 m², sources OpenStreetMap, Microsoft ML Buildings, candidate name Flagstaff Christian Fellowship.
Score 38.4 dist 1.6 m, name 'Flagstaff Christian Fellowship' (reuse), area 776.6 m2 = nave+annex+west addition footprint.
Identity: identity confident (name reuse); annex decomposition inferred.
Anchor = footprint ring vertex-mean (-111.65154363, 35.19536397), never the NRHP point
(-111.65154998799994, 35.195246213000075).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at -18.73°,
   u -24.1..11.0 m, v -10.9..16.2 m), roof form per evidence;
   cross-gables kept as intersecting legs where documented.
2. Openings/features: bay rhythm, doors/windows on modelled walls (never bbox),
   porches attached to modelled walls and legible.
3. Refinement: bands/cornices, chimneys/dormers only where evidenced, signage
   bands (lettering not modelled), steps/rails/piers as documented.

Palette wall [0.18, 0.16, 0.15, 1] / roof [0.3, 0.27, 0.25, 1] / accent [0.85, 0.55, 0.18, 1], texture stone —
from evidence materials, not generic tan. Heights eave 4.6 m / total
12.2 m. Nave eave 4.6/ridge 12.2 m (40 ft crest in nomination), steeple to 15.2 m (50 ft).
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow documented rhythm. Mapillary not used — NPS evidence as labelled above.

## Judge reviews

# Judge review - 91001576 First Baptist Church

Separate critical judge (not the sculptor), tranche az6-2. Compared candidate.gltf render and sculpt geometry against nomination Section 7 / inventory form and photos in cache-az6-2; renderer is tan/texture-blind, so materials scored from README palette/texture. Identity caps applied honestly per README identity_held flags.

Scores: 3/4/3.5/4/3.5 = 3.60
Verdict: PASS
Largest discrepancy: nave-plus-annex decomposition is over-long and boxy: annex reads as a second full nave and the slatted steeple is a plain box with pyramid cap
footprintProblem: complex

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).

Section 7 + photos: Gothic Revival uncoursed malpais boulders, Moenkopi red sandstone trim, steep shingle roof to 40 ft crest, wooden slatted steeple +10 ft with bell, buttresses, pointed-arch entry, amber windows, 70x39 ft original, 1949 north annex doubling area, small west addition. Pointed-arch entry/windows, buttresses with caps, dark stone/amber palette, steep roof and steeple height are captured; annex/connector/west-addition proportions and steeple slatting are coarse, dormer placement inferred.

Regression/detail: Gothic openings regular along nave/annex; steeple is a steeple (not spire/statue confusion) but under-detailed. Complex footprint with confident identity.
