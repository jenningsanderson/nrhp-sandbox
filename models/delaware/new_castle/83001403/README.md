---
nrhp_ref: '83001403'
name: Phillips, Thomas, Mill Complex
state: delaware
county: new_castle
city: Newark
address: 708 and 712 Nottingham Rd.
gers_id: b046793b-2a8f-472f-8017-7f601136ed6e
overture_version: 2
status: held
lon: -75.7771382125
lat: 39.69134785
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001403.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001403.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001403
anchor:
  lon: -75.7771382125
  lat: 39.69134785
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f2a8424dbef152c0017965cd7ed84340a598cd2dbef152c026eb26e77ad8434005f29139bbf152c01a0f5b1f7bd8434053020759bbf152c0f59c99057fd843407cf4e1b4bbf152c04ea0e3fe7ed843402f127fb9bbf152c0d1da238a7fd8434075e9ba4bbdf152c077a9c76c7fd843408d2b8947bdf152c0f56e87e17ed84340f2a8424dbef152c0017965cd7ed84340
  bbox:
  - -75.7772401
  - 39.6912507
  - -75.7770523
  - 39.6913922
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83001403 — Phillips, Thomas, Mill Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

Text N-6757 mill: 'banked, two-and-a-half story, gable-roofed... uncoursed rubble fieldstone at basement and first floor, weatherboarded frame at second story and attic'; Dutch doors each endwall; waterwheel lean-to NW. Photo p.7 confirms stone/frame split and steep roof.

## Match decision

Top candidate 'Thomas Phillips Mill' chosen; complex houses and merged unnamed footprint rejected. Model = mill only, rest of complex flagged.
Chosen GERS b046793b-2a8f-472f-8017-7f601136ed6e v2, score 34.9, dist 18.6 m,
area 221.2 m2, Overture height 5.732245922088623, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name 'Thomas Phillips Mill', evidence ['dist 18.6m', "name-sim 0.54 'Thomas Phillips Mill'"].
NRHP point [-75.77742517299998, 39.69145532600004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.7771382125, 39.69134785), unverified.
No Mapillary used; NPS text/photos sufficient.

## Model / stages / heights

15.5x13.2 m stone-below/frame-above mill, steep gable, north waterwheel lean-to, endwall Dutch doors.
1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination text and photos.
3. Materials/refinement: palette/texture (weatherboard), trim bands,
   cornices/pilasters/chimneys/dormers as documented; lettering not modelled.

Heights: eave 7.2 m, total 10.6 m. Banked 2.5-story mill: eave 7.2 m, ridge 10.6 m from Photo p.7 proportions; Overture height 5.73 m is below ridge, not total.
Uncertainties: Owner's/miller's houses in complex not modelled (separate footprints); lean-to exact extent from footprint strip; window placement partly random per text.

Stage-5 fix (NF23): rubble-fieldstone lower level lowered from 3.6 m
(half the eave) to 2.75 m per Photo p.7, frame upper story extended
down to meet it, lower sash/transition course/quoins adjusted to the
new stone top. Stone recoloured warm brown-grey [0.54,0.47,0.39]
('trim' bucket post-edit in sculpt.py main()) and roof changed to pale
cool metal [0.62,0.64,0.66], so stone no longer conflates with roof.
candidate.gltf = rounds/stage-5.gltf (cmp verified), render viewed:
stone reads as a lower band distinct from roof and weatherboard.

## Judge reviews

# Judge — 83001403 Phillips, Thomas, Mill Complex (NJ23, separate critical judge)

Final scores: 3.5/3.0/2.5/3.0/3.5 = 3.1
Verdict: HELD
Largest discrepancy: Rubble-fieldstone lower level is a flat dark-grey band half the wall height, conflating stone with roof material and overstating the stone story vs Photo p.7.
footprintProblem: none

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Banked 2.5-story steep-gable mill, stone-below/weatherboard-above split, north waterwheel lean-to, Dutch doors at both endwalls, attic sash and sparse/random openings follow the text. Features are thin: lean-to is a plain box with inferred door, quoins sit at corners rather than the documented original-block seam, and Dutch doors do not read as split doors. Materials: WALL palette [0.78,0.74,0.66] weatherboard texture (embedded texture mean RGB 200,187,168; wall has baseColorTexture, no baseColorFactor — renderer default disregarded) for the frame upper story, but lower stone uses roof baseColorFactor [0.40,0.38,0.36] with no stone texture, and trim is [0.88,0.83,0.72]. Model is the matched mill only; owner's/miller's houses are separate footprints, flagged not modelled.
Identity: Confirmed for the mill — named 'Thomas Phillips Mill' footprint and stone/frame form match; complex identity is incomplete by design. Random window placement is documented, not a regularity regression.

## Re-judge — stage 5 (NR18, separate judge, did not sculpt/fix)
Re-judge scores: 3.5/3.0/3.0/3.5/3.5 = 3.3
Verdict: HELD
Largest discrepancy: Rubble-fieldstone lower level is now correctly proportioned and colored but still a flat untextured band; waterwheel lean-to is a plain box and Dutch doors do not read as split doors.
footprintProblem: none
Justification: Photo p.7 mill view (cache-NC24) + stage-5 render viewed; candidate == rounds/stage-5.gltf. Stage-5 fix verified: stone lowered 3.6 m to 2.75 m, frame upper story extended down, stone recoloured warm brown-grey distinct from the new pale metal roof; no regression in sparse/random opening placement (documented) or steep-gable massing. Held on mean <3.5, features thin (quoins at corners, inferred lean-to door). Materials palette: wall textured weatherboard (baseColorFactor null, texture mean RGB 200,187,168), trim bucket recoloured [0.54,0.47,0.39] stone, roof [0.62,0.64,0.66] pale cool metal, accent [0.16,0.18,0.20]. Identity confirmed for the mill only (named 'Thomas Phillips Mill'); owner's/miller's houses separate, not modelled.
