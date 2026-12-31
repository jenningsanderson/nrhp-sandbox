---
nrhp_ref: '02000400'
name: Rooks County Courthouse
state: kansas
county: rooks
city: Stockton
address: 115 N. Walnut St.
gers_id: ed98a7e7-23a9-49da-a098-1172cfe8ee0b
overture_version: 2
status: finished
held_reason: null
lon: -99.27410778
lat: 39.43749878
eave_height_m: 12.8
total_height_m: 13.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000400.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000400.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000400
sculpt: sculpt.py
anchor:
  lon: -99.27410778
  lat: 39.43749878
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000001f871cb688d158c01ab09a9dfbb743405b2ca0ab88d158c04b2f7b2304b84340b47169a189d158c00a6eff2504b84340e911fea089d158c092ad2ea704b8434006da1d528cd158c0632992af04b84340d03989528cd158c045589e5104b84340be2720378dd158c09956f95404b84340174273428dd158c061a417b5fbb74340e89260608cd158c00ea6bcb1fbb74340b2f2cb608cd158c032964451fbb743401391aba289d158c0621ae148fbb74340483140a289d158c0d9ee1ea0fbb743401f871cb688d158c01ab09a9dfbb74340
  bbox:
  - -99.2742468
  - 39.4373561
  - -99.2739667
  - 39.437643
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 51cdd608-4c7e-4f34-97d0-eb1f9e9a299d
  judge_agent: 720ef408-ccf7-4751-ab30-250230a175cb
  fix_agent: 76c236b9-0b45-455f-90d6-1c51a6a038bd
  rejudge_agent: eaa83a2a-5d5a-4113-9574-86edc5d6f978
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000400 — Rooks County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/refinement, = candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1921-24 Classical Revival four-story courthouse, approx 97x77x45 ft, Bedford limestone veneer/dressed detailing over brick, flat roof with dentil cornice, rusticated base, east primary facade to Walnut St with five recessed centre bays defined by hexastyle fluted Ionic columns in antis + paired Ionic pilasters, seven bays E/W, five N, three S, centre entrances each facade, paired metal casement windows (6 lights; transoms first/second floors), inscription Rooks County Court House under east cornice, torcheres, c.1974 four-story south limestone addition (elevator/stair, ramp entrance, salvaged windows). Photos 1-3 viewed.

## Match decision

score 115.0 point-in-footprint, name-sim 1.00, dist 0.0m, area 731.9m2, margin 100.9; footprint 24.1x31.7m converges with stated 77x97ft (E-W x N-S). Identity confident. Note duplicate candidate appearance under demolished 05000555 is this courthouse, not that building.
Anchor = primary footprint ring vertex-mean (-99.27410778, 39.43749878),
never the NRHP point [-99.27402653399997, 39.437464146000025].

## Model / stages / palette / heights

1. Massing rooted in footprint axes (u=east, v=north), explicit dimensions in sculpt.py.
2. Openings/features per Section 7/photos as above.
3. Refinement: bands/cornices/columns/marquee/crosses/steps as documented; lettering not modelled.

Heights eave 12.8 m / total 13.7 m. Palette wall [0.82, 0.78, 0.68, 1],
roof [0.45, 0.44, 0.42, 1], accent [0.28, 0.3, 0.33, 1], texture stone.
Gaps/inference flagged in held_reason and match decision; unseen elevations
follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 02000400 Rooks County Courthouse (independent judge, did not sculpt)

Scores: 4/4/4/4/5 = 4.20
Verdict: PASS
Largest discrepancy: The five recessed centre bays with hexastyle Ionic columns in antis are flattened — columns stand on the east wall plane with a full seven-bay window grid behind them, so the recessed portico depth in the photos is lost.
footprintProblem: none

Evidence checked: Section 7 text and Photos 1-2 in cache-ks1-4; candidate.gltf render. Wall colour is carried by texture.
Critique: Massing/roof 4 — four-storey flat-roof limestone block, 13.7 m total matching stated 45 ft, c.1974 south addition shown as a shallow projection. Openings/bays 4 — seven bays E/W, five N, three south-addition bays, centre doors; paired casements reduced to single units. Features 4 — six Ionic columns, entablature/inscription band, dentil cornice band, rusticated base, torcheres. Materials/color 4 — Bedford limestone palette with stone texture. Footprint fit 5 — point-in-footprint, name match, 24.1x31.7 m converges with stated 77x97 ft.
Regression/detail check: Window grid regular, no overlapping complexity; no invented spire/statue/chimneys/dormers; inscription lettering omitted, band only.
