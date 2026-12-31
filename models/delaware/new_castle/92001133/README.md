---
nrhp_ref: '92001133'
name: Johnson Home Farm
state: delaware
county: new_castle
city: Taylor's Bridge
address: Co. Rd. 453 E of jct. with DE 9, Blackbird Hundred
gers_id: 7af8a106-a659-48e5-a293-eb500069796c
overture_version: 4
status: held
lon: -75.58260253
lat: 39.41159273
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001133.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001133.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001133
anchor:
  lon: -75.58260253
  lat: 39.41159273
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000f89fa12449e552c06c8f83b7acb44340ecc3d55c49e552c0609912a4adb443402fea494f47e552c0c444decdaeb4434029417fa147e552c04d987a27b0b44340b7859d1848e552c035fa87e3afb44340bd2bcc8c48e552c052c543ceb1b443404b6d4eca49e552c052dfe819b1b4434063810aa249e552c076734c71b0b443402058fa754ce552c02a8018d7aeb443404ac33a9f4be552c00283a44fabb44340f89fa12449e552c06c8f83b7acb44340
  bbox:
  - -75.5827918
  - 39.411478
  - -75.5824774
  - 39.4116762
publishable: false
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 92001133 — Johnson Home Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status held pending independent judge.

## Evidence

- "two-story, five-bay, gable-roof, post-and-plank building with interior brick chimneys at each gable end"; "overall dimensions of 39' wide x 22' deep"; "exterior walls are covered with composite shingling resembling red brick"
- "front (north) elevation is symmetrically fenestrated with a five-bay arrangement ... A one-story shed-roof porch shelters the three ground floor center bays"
- "rear (south) elevation has four windows and a central door on the first floor and five windows on the second floor. ... west elevation has one window on the first floor and two windows in the attic"
- Wing: "two-story wood frame wing ... abuts the east side"; "one-story enclosed porch with a shed roof ... extends the entire length of rear elevation of the kitchen wing" (wing date given as mid-19th c. Sec.7 p.1 and early-19th c. p.2)
- Photo ph01 front looking south: dark shingled walls, wing left/east lower, center porch. Outbuildings not modelled.

## Match decision

Top candidate chosen by default (score 34.7 >= 34): unnamed Microsoft ML footprint, dist 5.3 m, area 289.9 m2, roughly double text main+wing area and merged/oversize southward. No name/address evidence; identity medium - nearest footprint at NRHP point, L-shape compatible with main+east wing. Main sized to text 39x22 ft and wing fitted inside footprint; south footprint excess (v<-4 in frame) and east excess unmodelled; front porch outside footprint north edge added from text/photo.
Chosen GERS 7af8a106-a659-48e5-a293-eb500069796c v4, score 34.7, dist 5.3 m,
area 289.9 m2, Overture height 5.563693046569824, name None,
evidence ['dist 5.3m']. NRHP point [-75.58275629899998, 39.41164673800006] (never the anchor).
Anchor = footprint ring vertex-mean (-75.58260253, 39.41159273), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (shingle-wall), trim bands,
   cornices/porches/chimneys/dormers as documented; lettering not modelled.

Heights: eave 6.2 m, total 9.2 m. Eave 6.2/ridge 8.7m two-story from ph01, chimneys 9.2; wing eave 5.6/ridge 7.7. Overture height 5.56m below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

## Uncertainties

Identity medium (unnamed ML footprint, oversize/merged); wing size inferred from photo; south/east footprint excess unmodelled; wing date discrepancy in text noted.

## Stage 5 fix (fixer NF35, judge NJ32 HELD)
Largest discrepancy was oversize/merged ML footprint (~double text area) with south/east excess unmodelled and front porch outside footprint. Extended east kitchen wing east to u=4.6 toward footprint east lobe with regular 3-bay north fenestration (ph01, centre opposing entry), and enclosed rear porch south to footprint step v=-4.5 at full wing length (text); added documented rear bulkhead door. Remaining south/east excess is merged courtyard/outbuilding area and front porch is documented text/photo evidence outside the ML footprint — both left honest rather than invented. Render checked; rounds/stage-5.gltf byte-equal to candidate.gltf (cmp).

## Judge reviews

# Judge — 92001133 (separate critical judge NJ32, did not sculpt)

Final scores: 3.5/4.5/3.5/4.0/2.5 = 3.6
Verdict: HELD
Largest discrepancy: Unnamed oversize/merged ML footprint roughly double text area, with south/east excess unmodelled and front porch outside the footprint.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps); pass requires mean >=3.5, none <3, footprint >=3. Materials judged from sculpt.py palette/texture, not renderer wall default. Evidence: README, sculpt.py, candidate render, nomination text/photos in cache-NC31.

Identity only medium: unnamed footprint, no name/address evidence, nearest at NRHP point with L-shape compatible with main plus east wing — unsure-match risk noted, primary problem merged. Model itself is strong: main sized to text 39x22 ft, documented front/rear/west opening counts exact and regular, lower east wing, enclosed rear porch, three-column front porch and end chimneys. Palette dark red-brown shingle-wall matches composite brick-resembling shingling, weathered shingle roof plausible. Held on footprint fit below bar despite passing mean.

## Re-judge — stage 5 (independent re-judge NR28, did not sculpt or fix)

Re-judge scores: 3.5/4.0/3.5/4.0/2.5 = 3.5
Verdict: HELD
Largest discrepancy: Unnamed oversize/merged ML footprint still roughly half unmodelled (south strip and east lobe), front porch outside the footprint, and identity only medium.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5, 0.5 steps); pass requires mean >=3.5, none <3, footprint >=3. Verified candidate.gltf is byte-identical to rounds/stage-5.gltf (cmp) and rendered the candidate myself; compared against nomination text/photos in cache-NC31 and the prior JUDGE.md. Materials scored from sculpt.py palette/texture (dark red-brown shingle-wall WALL 0.42/0.28/0.22, weathered shingle roof, pale trim enclosed porch), not the flat renderer's beige walls.

Identity medium: unnamed ML footprint, no name/address evidence, nearest at the NRHP point with an L-shape compatible with main plus east wing — unsure-match risk remains, primary problem merged. Stage-5 eastward wing extension, full-length enclosed rear porch to the v=-4.5 step and bulkhead door improve coverage, and the main block keeps its exact documented opening counts and regular bays with no regularity regression. Held on footprint fit: modelled volumes still cover only about half the 290 m2 polygon (south excess below the main block and the east lobe beyond u=4.6 unmodelled; ground slabs do not count as building coverage), and the extended 3-bay wing is wider relative to the main block than ph01 suggests, with the enclosed porch a blank pale box lacking openings.
