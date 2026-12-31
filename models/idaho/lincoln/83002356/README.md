---
nrhp_ref: '83002356'
name: Anasola, Jose and Gertrude, House
state: idaho
county: lincoln
city: Shoshone
address: 120 N. Alta St.
gers_id: 12bccdbf-d39c-433a-a727-f7fc430ee716
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.4038615
lat: 42.936774
eave_height_m: 6.0
total_height_m: 9.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002356.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002356.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002356
sculpt: sculpt.py
anchor:
  lon: -114.4038615
  lat: 42.936774
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000919db7b1d9995cc0ccb8a981e6774540f7b0170ad8995cc0ccb8a981e6774540f7b0170ad8995cc0710514eae9774540919db7b1d9995cc0710514eae9774540919db7b1d9995cc0ccb8a981e6774540
  bbox:
  - -114.403912
  - 42.936722
  - -114.403811
  - 42.936826
footprint_problem: none
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002356 — Anasola, Jose and Gertrude, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, = candidate). No stage-4 (judge gate
has not run).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photo viewed: two-story lava-rock house approx 26x30 ft, basement, truncated pyramid composition-shingle roof, centered yellow brick chimney, narrow eaves with exposed rafter ends, dressed-stone front on narrower dimension, centered front door flanked by two double-hung windows, three second-floor windows exactly over door/windows extending to top of wall, large lava-slab lintels, porch removed.

## Match decision

Chosen GERS 12bccdbf-d39c-433a-a727-f7fc430ee716 v2, score 37.9, dist 2.1 m, area 94.6 m2, Overture 2026-12-16.0. Score 37.9, dist 2.1 m; 8.2x11.4 m rectangle converging with documented 7.9x9.1 m plus eaves; footprint problem none.
Anchor = footprint ring vertex-mean (-114.4038615, 42.936774), never the NRHP point
(-114.40393814799995, 42.93675876200007).
Footprint problem: none.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 90°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: plain sash/arch/shop/door openings at documented
   counts and bay rhythm; no X/star fan geometry, no lettering, no statue.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers and
   documented features seated/grounded; wall baseColorFactor set to the
   documented wall colour (not beige).

Heights eave 6.0 m / total 9.9 m from nomination form,
documented dimensions and photo proportion.
Wall [0.3, 0.26, 0.22, 1], roof [0.36, 0.33, 0.3, 1], accent [0.08, 0.11, 0.14, 1], texture stone.
Gaps: Front taken as south narrow end; orientation to Alta St unverified. No porch (removed).

## Stage 5 fix (2026-12-31, after HELD stage-3 judge 4/3/3/3/3 = 3.20)

Plan corrected to documented 30 x 26 ft (9.1 x 7.9 m, was elongated); centred yellow-brick chimney made larger, light and proud of the truncated pyramid roof (total incl. chimney 9.9 m). FootprintProblem none.
footprintProblem: none. Candidate equals `rounds/stage-5.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.

## Stage 6 targeted fix (2026-12-31, after independent re-judge)

Root cause found: E/W face segments offset openings INWARD, sinking the centred front door and end windows inside the wall. Segments corrected (exterior on right of a->b), openings made proud (glazing offset 0.16, dark [0.10,0.14,0.18]), walls panelized. Centred front door + flanking sash + 3 upper windows now visible on narrow front; both long sides and rear fenestrated; centred chimney widened and trim material recoloured yellow brick [0.85,0.60,0.25] with dark brick courses, proud of truncated pyramid (roof top lowered to 8.6 m, chimney 9.9 m). Render-verified 4 azimuths z-buffered: door, side windows and yellow chimney all visible. footprintProblem: none.
Candidate equals `rounds/stage-6.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.

## Judge reviews

Judged: rounds/stage-3.gltf (independent judge, 4 rotations vs nomination text/photos)
Scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: Centered yellow-brick chimney is missing and the footprint is elongated versus 26x30 ft
footprintProblem: none
Final scores: 4/2/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Centered front door is missing (six windows, no door on any facade) and side walls are blank; chimney reads beige, not yellow brick
footprintProblem: none
Final scores: 4/4/3/3/3 = 3.40
Verdict: HELD
Largest discrepancy: Centred door and yellow-brick chimney now visible, but yellow trim frames every opening/steps instead of lava-slab lintels with no lumber fittings
footprintProblem: none
