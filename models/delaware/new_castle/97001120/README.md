---
nrhp_ref: '97001120'
name: Penn Farm of the Trustees of the New Castle Common
state: delaware
county: new_castle
city: New Castle
address: 807 Frenchtown Pike
gers_id: 23f6a77e-ebbc-49f7-beed-40ad4cf2ea32
overture_version: 2
status: finished
lon: -75.59226677777778
lat: 39.667245933333334
eave_height_m: 6.4
total_height_m: 10.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001120.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001120.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001120
anchor:
  lon: -75.59226677777778
  lat: 39.667245933333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f40071b2e8e552c0b972f6ce68d5434077dcf0bbe9e552c0a64984a169d5434047f99342eae552c0a721aaf067d54340a2ddd737e6e552c067b4554964d54340ba22426de5e552c07242322e66d54340252f21d5e6e552c084efa25467d543403d1867c2e5e552c082870e266ad54340d14433aae7e552c08181d6b26bd54340f40071b2e8e552c0b972f6ce68d54340
  bbox:
  - -75.5924231
  - 39.667123
  - -75.5921281
  - 39.6673492
publishable: true
held_reason: null
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001120 — Penn Farm of the Trustees of the New Castle Common

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text Section 7 + Photos viewed (south elevation, east gable/north). Quoted: "three distinct sections arranged on an east-west axis"; "a two-story, three bay brick section; a two-story, four bay frame section; and a one-story frame shed"; "height of the building's sections descend from east to west"; "six bay porch" on frame south facade; brick "six-course American Common bond" with weathered yellow ochre/white paint; frame/shed aluminum siding; asphalt shingle roofs. Barn, granary, milk house, carriage shed and other outbuildings NOT modelled. MATCH DECISION: top candidate (named Trustees of the New Castle Commons Office, score 66.0, polygon-overlap 1.00) chosen -- the farmhouse now serves as the Trustees office and its 25 m strip matches the three-section farmhouse; second candidate named Penn Farm (score 34, 179.9 m2 rectangle to the west) rejected as the bank barn. The footprint's north block (merged later office addition) is not modelled.

Identity confidence: confident. Chosen GERS 23f6a77e-ebbc-49f7-beed-40ad4cf2ea32 v2,
score 66.0, dist 22.1 m, area 300.4 m2,
Overture height None, sources ['OpenStreetMap'], name "Trustees of the New Castle Commons Office",
evidence ['dist 22.1m', 'polygon-overlap 1.00 of footprint', "name-sim 0.73 'Trustees of the New Castle Commons Office'"]. NRHP point [-75.59224050266664, 39.66692960633338] (never the anchor).
Anchor = footprint ring vertex-mean (-75.59226677777778, 39.667245933333334), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: brick east / frame middle / shed west sections along the footprint strip in uv frame at -30 degrees, descending heights, south porch.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture, trim bands, chimneys/dormers/
   porches as documented.

Heights: eave 6.4 m, total 10.1 m (see sculpt.py SPEC note).
Uncertainties: footprint merges farmhouse with a north later addition (not modelled, footprint fit will read partial); section splits proportioned from bay counts; brick paint weathering represented by muted brick tone, frame/shed siding by trim material; anchor unverified.

## Judge reviews

# Judge NJ34 (independent, did not sculpt) — 97001120 Penn Farm of the Trustees of the New Castle Common

Final scores: 4.0/4.0/4.0/3.5/3.0 = 3.7
Verdict: PASS
Largest discrepancy: The footprint's north block (merged later Trustees-office addition) is unmodelled, so the model fills only the southern farmhouse strip of the 300.4 m2 footprint.
footprintProblem: merged

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Justification: Massing is the strongest of the three: two-storey three-bay brick east section, two-storey four-bay frame middle, and one-storey shed west, single-pile with heights descending east-to-west and corresponding roof breaks, exactly as Section 7 and Photo 03 show; only the shed's L-shape is simplified to a rectangle. Openings follow the text — brick three bays north and south with door in the west bay of the south front, east gable two first-floor plus two attic windows flanking the interior chimney (Photo 05), regular four-bay frame south front, irregular three-bay frame north, frame west attic pair, and shed windows — with clean bay rhythm and no regression; a north brick door visible in Photo 05 is omitted. Features are right: six-post south porch running the frame front and over the shed's eastern bay, brick east chimney plus two frame brick chimneys at ridge midpoint and west interior, and cornice bands. Materials scored from sculpt.py, not the flat render: brick texture with WALL [0.58,0.40,0.34] reads as plain red-brown brick, whereas Section 7/Photo 03 show weathered yellow-ochre/white paint over the brick, so it is too red and saturated; trim [0.88,0.83,0.72] suits the white aluminium siding of frame/shed and roof [0.28,0.27,0.26] suits asphalt shingles. Footprint fit is borderline by design: the farmhouse strip is correctly placed and sized within the footprint, but the merged north addition is omitted, so fit is partial rather than full.

Identity confidence: confident — top candidate (Trustees of the New Castle Commons Office, score 66.0, polygon-overlap 1.00) is the farmhouse in its current office use and its strip matches the three-section form in the photos; the rejected second candidate named Penn Farm is the bank barn, so this is not a wrong-building match, anchor unverified as flagged.
