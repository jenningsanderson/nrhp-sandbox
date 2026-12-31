---
nrhp_ref: '73000545'
name: Huguenot House
state: delaware
county: new_castle
city: Taylors Bridge
address: W of Taylors Bridge on DE 9
gers_id: 8cef2cc2-3bbd-494d-b557-39e5ab8623fa
overture_version: 2
status: held
lon: -75.6157412
lat: 39.40041721428572
eave_height_m: 6.2
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000545.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000545.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000545
anchor:
  lon: -75.6157412
  lat: 39.40041721428572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000a21f573467e752c042bdcfa744b34340cfabf01d6be752c08cf1063d40b343402f75464a69e752c0ed1f555e3cb343400053060e68e752c099edafc33db343406bbea5f768e752c09e769db23fb34340a2f4e04966e752c0a8740bb842b34340a21f573467e752c042bdcfa744b34340
  bbox:
  - -75.6159129
  - 39.4002798
  - -75.6156182
  - 39.4005327
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73000545 — Huguenot House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (not yet judged).

## Evidence

Text Sec.7 + Photos pp.1-2 viewed (front from NE; rear/wing view). 'four-bay brick structure with a lower brick wing to the west'; originally three-bay side-hall, bay + wing added; north front Flemish bond, belt course/pent-eave evidence, portal 'west center bay' with rectangular light + cantilevered shed roof; 'roof on the south facade, like the north, contains no dormers and is terminated by the chimney stacks at the east and west gable walls'; south east-center bay blank; east gable stuccoed with 'two symmetrically placed circular windows in the gable', west gable rectangular; lower wing rebuilt, early Flemish patch at junction. Photos: shutters, shed hood over door, wing with white siding east face + shed lean-to, brick south gable.

## Match decision

REASSIGNED: top candidate 8f3e45fc (score 90, point-in-footprint, 734.6 m2 unnamed Microsoft ML diamond) rejected as merged farm-complex blob far larger than a 4-bay house + wing; chosen candidate 1, exact name 'Huguenot House', score 25.0, dist 63.2 m, 272.4 m2, centroid matches published coordinates 39.400454,-75.615802 (798 Taylors Bridge Road) vs candidate centroid 39.40041,-75.61577. NRHP point sits in the southern ML blob, ~63 m south of the named house.
Chosen GERS 8cef2cc2-3bbd-494d-b557-39e5ab8623fa v2, score 25.0, dist 63.2 m,
area 272.4 m2, Overture height 4.514448642730713, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Huguenot House', evidence ["name-sim 1.00 'Huguenot House'"]. NRHP point [-75.61610594499996, 39.39976063800003] (never the anchor).
Anchor = footprint ring vertex-mean (-75.6157412, 39.40041721428572), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

Form modelled: Main u[-3.1,14.3] v[0,8.1] (u=NE axis, north front v+ side) 4 bays, gable axis u, end chimneys, circular east-gable windows; lower west wing u[-11.1,-3.1] v[-8.1,8.1] gable axis v, pale east face/lean-to shed on south-east side.

1. Massing (stage-1): footprint-rooted volumes and roof forms per evidence above.
2. Openings/features (stage-2): doors/windows/bays per Section 7 and photos.
3. Materials/refinement (stage-3 = candidate): palette/texture (brick), bands,
   chimneys/dormers/porch detail as documented.

Heights: eave 6.2 m, total 8.9 m. Main eave 6.2/ridge 8.9 m (2 story + attic, Photos), lower wing eave 4.6/ridge 6.8; Overture height 4.51 m below ridge, not total.
Uncertainties: Main/wing split at u=-3.1 inferred from footprint notch; wing north face flush with main front in footprint though Photo p.1 wing is tree-hidden; wing material mixed brick/white siding approximated; anchor unverified, reassigned match flagged.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

5. Stage-5 fix (judge HELD 2.6, largest discrepancy: oversized square
   west wing + overstretched main, beige materials, pale-X south windows):
   main shortened 17.4->14.6 m (4 bays at 3.4 m), west wing shrunk
   8.0x16.2 -> 6.5x10.5 m with lower ridge (6.4 m), now inside the
   too-big footprint; wing east face + lean-to white siding (trim
   [0.93,0.92,0.88]) against red brick WALL [0.42,0.24,0.18] written as
   baseColorFactor over a light brick pattern so flat renderers ignoring
   the texture read brick vs white. South windows fixed at the cause:
   Builder.outward() flipped against the footprint centroid (south face
   north of it), burying accent behind trim; B.c now centred on main
   block, then wing, and walls panelized so the painter renderer does
   not wedge over openings. Full brick gable-end chimney stacks added.
   Render checked: narrower lower wing, white lean-to/east face, dark
   regular south windows with east-center first-floor bay blank.
   candidate.gltf = rounds/stage-5.gltf.

## Judge reviews

# Judge NJ11 — 73000545
Final scores: 3.0/2.5/3.0/2.0/2.5 = 2.6
Verdict: HELD
Largest discrepancy: West wing is an oversized square block with pyramid-like roof and main is overstretched, versus Photos' narrower lower wing with white-sided lean-to.
footprintProblem: too-big
Identity confidence: Medium-high — reassigned exact-name footprint matches published coordinates, but NRHP point is 63.2 m away in a rejected merged blob and 272.4 m2 is large for house+wing.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): Massing: four-bay main/end chimneys/no dormers correct in principle, but main 17.4 m long and wing 8x16.2 m dwarf photo proportions. Openings: north four bays/portal, blank south east-center bay and circular east-gable windows coded, but south windows render as pale X shapes (reversed) and wing fenestration is generic. Features: belt/water courses, shed hood, chimneys present. Materials: red brick and white wing siding both render beige. Footprint: name/coordinate reassignment plausible, area/wing extent too big.
Separate critical judge; did not sculpt. Compared README/sculpt.py, cached nomination text/photos (cache-NC9), and render in judge-scratch-NJ11/73000545.png. Pass bar mean>=3.5, no category <3, footprint>=3.

# Re-judge NR10 — 73000545 (stage-5)
Re-judge scores: 3.5/3.5/3.5/4.0/2.5 = 3.4
Verdict: HELD
Largest discrepancy: Footprint remains too-big and reassigned (272.4 m2, NRHP point 63.2 m away in rejected merged blob); stage-5 shrinks the model inside it rather than fitting it, and the wing roof still reads steep/broad.
footprintProblem: too-big
Identity confidence: Medium-high — reassigned exact-name footprint matches published coordinates, but NRHP point is in a rejected merged blob.
Justification (massing/roof, openings/bays, features, materials/color, footprint fit): Stage-5 improvements verified in render judge-scratch-NR10/73000545.png vs Photos pp.1-2 (cache-NC9): main shortened to 14.6 m four bays, west wing shrunk to 6.5x10.5 m lower (ridge 6.4 vs main 8.9), white lean-to/east face against brick, south windows now regular dark rectangles with east-center first-floor bay blank (pale-X defect fixed), full gable-end chimney stacks, belt/water courses, shed hood, circular east-gable windows in code — no regression. Materials on palette/baseColorFactor, renderer beige not penalised: wall red brick [0.42,0.24,0.18] vs trim white siding [0.93,0.92,0.88]. Held solely on footprint fit 2.5 (<3): proportions now photo-like only by under-filling the too-big footprint. candidate.gltf byte-identical to rounds/stage-5.gltf. Separate judge; did not sculpt/fix. Pass bar mean>=3.5, none<3, footprint>=3 — footprint fails.
