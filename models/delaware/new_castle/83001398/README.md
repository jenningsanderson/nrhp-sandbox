---
nrhp_ref: '83001398'
name: Meteer Store House
state: delaware
county: new_castle
city: Newark
address: 325 Paper Mill Rd.
gers_id: 1e06ac3d-0463-457d-8b94-a0295d577ea7
overture_version: 2
status: finished
lon: -75.750088075
lat: 39.691968349999996
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001398.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001398.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001398
anchor:
  lon: -75.750088075
  lat: 39.691968349999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ffcbb56801f052c0cef9ced490d84340352acb6b00f052c03e0b9d3292d843406a23e87901f052c02b24aa0194d84340ff243e7702f052c0bb12dca392d84340ffcbb56801f052c0cef9ced490d84340
  bbox:
  - -75.7501505
  - 39.6919199
  - -75.7500257
  - 39.6920168
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001398 — Meteer Store House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Text D: 'stone, one-and-a-half-story, gable-roofed building set into the side of a slight hill. Its walls are constructed of uncoursed rubble fieldstone with emphasized structural quoining. A stone marker inscribed "T.M. 1808" is set into the north gable. The building is entered at the lower grade level on the south endwall through a single door. Two sash windows light the building - one on the south and one on the east elevation. A pair of garage doors have been installed on the north elevation'. Photos: east elevation, 3/4 from west showing garage doors + small window.

## Match decision

REASSIGNED from wrong NRHP point: top candidate 'Newark Opera House' (score 34.7, dist 5.3 m, area 576 m2) and all Main-St candidates rejected — nomination is 325 Paper Mill Rd between road and White Clay Creek, ~970 m north. Chosen exact-name 'Meteer Storehouse' gers 1e06ac3d v2 from Overture 2026-12-16.0 cache at 39.691955,-75.750082, area ~57.1 m2, height 3.64 m. Footprint ANG42: u-3.47..3.47 (NE-SW), v-4.12..4.13 (NW-SE ridge); north gable = +v end.
Identity confidence: confident (exact name + address coords + small stone form); NRHP point erroneous. Chosen GERS 1e06ac3d-0463-457d-8b94-a0295d577ea7 v2,
score None, dist None m, area 57.1 m2,
Overture height 3.6437087059020996, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name "Meteer Storehouse",
evidence ["exact name 'Meteer Storehouse' in Overture cache at 39.691955,-75.750082 (325 Paper Mill Rd); NRHP point ~970 m south on E. Main St is wrong"]. NRHP point [-75.74971884399997, 39.683258092000074] (never the anchor).
Anchor = footprint ring vertex-mean (-75.750088075, 39.691968349999996), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   cornices/buttresses/chimneys/dormers as documented; lettering not modelled.

Heights: eave 3.4 m, total 5.4 m. Eave 3.4/ridge 5.4 m (1.5-story stone storehouse, Photos pp.1-2; Overture height 3.64 m ~eave).
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Judge reviews

# Judge review — 83001398 Meteer Store House (NJ24, separate critical judge, did not sculpt)

Final scores: 4.0/3.5/3.5/3.5/4.0 = 3.7
Verdict: PASS
Largest discrepancy: Extra west-elevation and north-gable windows contradict the nomination's "Two sash windows light the building — one on the south and one on the east elevation."
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Identity confidence: confident — exact Overture name "Meteer Storehouse" at 325 Paper Mill Rd. between road and White Clay Creek; the NRHP point ~970 m south on E. Main St. was correctly rejected.

Justification: Cached nomination text and east/west photos in cache-NC23 checked; candidate rendered to judge-scratch-NJ24/render-83001398.png and viewed. Massing 4.0: small 1.5-story rectangular stone block with gable roof and north/south gable ends matches the storehouse form; the hillside grade change is not modelled. Openings 3.5: south single door plus sash, east sash and north garage doors are as documented and regular, but two undocumented windows are added. Features 3.5: emphasized corner quoining, eave band and T.M. 1808 datestone (lettering not modelled) are present. Materials 3.5: grey-brown rubble-stone palette/texture, dark roof and brown accent are appropriate (renderer shows wall texture as beige; palette judged from sculpt.py); quoins render as pale stacked blocks, stronger than the photo. Footprint 4.0: ~57.1 m2 rectangle fits the building cleanly with no merged neighbour.
