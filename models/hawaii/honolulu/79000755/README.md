---
nrhp_ref: 79000755
name: Alexander and Baldwin Building
state: hawaii
county: Honolulu
city: Honolulu
address: 822 Bishop St.
gers_id: b35197ca-e94a-498a-a5f0-15e9d3120cc0
status: held
held_reason: "4438m2 possible merged block footprint unverified; Dickey roof reads shallow truncated hip"
footprint_problem: too-big
lon: -157.86194913
lat: 21.309924875
eave_height_m: 14.5
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79000755.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79000755.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79000755
quality:
  verdict: HELD
  mean: 2.90
  scores: {massing_roof: 2.5, openings_bays: 3.5, features: 3, materials_color: 3, footprint_fit: 2.5}
  footprint_problem: too-big
  held_reason: "4438m2 possible merged block footprint unverified; Dickey roof reads shallow truncated hip"
  review_status: "independent re-judge after stage-5 fix (rejudge-3.json); see JUDGE.md"
  evidence_label: "photo-reviewed: nomination Text Sec.7 + Photos cache; fresh renders both views"
sculpt: sculpt.py
anchor:
  lon: -157.86194913
  lat: 21.309924875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000c8073d9b95bb63c077df8cf5684f3540e98a08b595bb63c0122e8958694f3540aa4ab61596bb63c06033654c664f35408643256496bb63c079d78f03654f35405452cce696bb63c068e89fe0624f35404f24f32399bb63c03727405e594f35407c838a0599bb63c07aeef3ce574f35408af5fc1f96bb63c0f4f3f0af2f4f3540676a6d7594bb63c01f40d01b384f35407ff78e1a93bb63c0c2f05bbe3f4f3540c71cba8f92bb63c04f71c1be424f354005b3f80394bb63c000e5efde514f3540e4ea11b493bb63c0b8184d78534f35409d0d9eae93bb63c08dad0c4f544f3540f302eca393bb63c093dad5f5554f3540f6589f1793bb63c067bf492e5a4f3540f0671dfa93bb63c0986c3cd8624f35407bb5487f94bb63c021ac6b59634f354058c5c0df94bb63c0b75d0df5604f35409cf05c2995bb63c02c6e92d5634f3540c8073d9b95bb63c077df8cf5684f3540
  bbox:
  - -157.8624439
  - 21.3093214
  - -157.8616408
  - 21.3102012
publishable: false
---

# 79000755 - Alexander and Baldwin Building

Standalone `sculpt.py` (no arguments, writes `candidate.gltf`; FOOTPRINTS
literal GERS/version/outline, WKB verified against outline). Rounds in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement = candidate). `render.png` rendered
and compared with nomination photos. No JUDGE.md (judge pending).

## Evidence
Nomination Text Section 7 + Photos viewed (corner Queen/Bishop, main
entrance, detailing, 4th-floor lanai railing, entry interior; B/W):
4-story steel/concrete, Dickey high double-pitch tile roof wide overhangs
exposed rafters, 4th-floor projecting balcony around building, 3rd-floor
deeply recessed window band, ground+2nd two-story recessed openings with
decorated spandrels, 2-story entry portico six square decorated columns +
entablature, travertine/terra-cotta walls, bronze doors/windows, set back
on three sides with palms length of block.

## Match
Score 38.8, dist 1.2 m, margin over next 15.4. Candidate b35197ca named
"Walmart" in Overture rejected as identity name but footprint accepted
flagged: 77 m Bishop St facade edge at NRHP point, Queen St corner,
block-length massing converges with photo/nomination; Walmart is a
tenant/other-use label, not the historic building. Height 25 m/6 floors
rejected (nomination 4 stories). Footprint 4438 m2 is oversize/possibly
merged block outline with NE notch; modelled main rectangle inset
(u -24..48, v -40..6 in -61 deg frame), notch not modelled. Held.

## Stages
1. Massing: inset main block, truncated double-pitch Dickey hip, balcony
   edge, portico entablature.
2. Openings/features: 13 Bishop bays (two-story openings, 3rd band, 4th
   windows), rear/end bays, six portico columns, main door.
3. Materials/refinement: spandrel/cornice/balcony/eave bands, Bishop
   pilasters, entablature band, steps. Roof quads segmented after render
   showed large-quad painter artifact; balcony solid slab replaced by
   perimeter band for same reason.

## Palette / heights
Travertine warm stone walls, red-brown tile roof, bronze accent.
Eave 14.5 m / total 19.0 m estimated from 4 stories + Dickey roof.

## Gaps
Footprint identity/merged extent unverified; bay count 13 from photo
rhythm approximate; carved ornament, tile murals, exposed rafters not
modelled individually; colours from B/W photos + text assumed tones.

## Stage 5 fix round (independent re-judge HELD mean 2.90)

Prior independent judge: mean 2.50, verdict HELD (full scores/largest discrepancy in `JUDGE.md`, unchanged). Changes addressing the largest discrepancy: Four floors articulated: projecting 4th-floor balcony slab + railing all round, dark recessed 3rd-floor band with re-cut windows, spandrel panels in two-story Bishop bays; deeper Bishop portico with six forward square columns; Dickey pitch-break tile row + exposed rafter tails.

Regression/detail pass: openings kept regular/symmetrical; silhouette details checked against nomination text/photos; no complexity added without evidence. `uv run python sculpt.py` builds `candidate.gltf` (exit 0), saved as `rounds/stage-5.gltf`. No final verdict/score set here — independent re-judge follows.
