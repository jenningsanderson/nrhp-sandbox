---
nrhp_ref: '84003148'
name: Love County Courthouse
state: oklahoma
county: love
city: Marietta
address: 100 S. 4th St.
gers_id: 71dbfb36-af93-448a-8dab-e52001fe9de4
overture_version: 2
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held: exact-name footprint 184 m from NRHP point,
  larger than nomination quadrangle; awaiting judge'
lon: -97.12108416875
lat: 33.93697026875
eave_height_m: 10.6
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003148.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003148.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003148
sculpt: sculpt.py
anchor:
  lon: -97.12108416875
  lat: 33.93697026875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000210000009db58075c14758c08a141450f2f740405b1f7b62c24758c0d841caf4f0f7404097adf545c24758c0a35c1abff0f74040f0c74851c24758c056f31c91eff74040319d3127c34758c00828c3a7eff74040e4d1d73dc34758c0aa115553edf74040ba3ebd63c24758c0631dd83bedf740408bba206cc24758c07b4b395fecf74040d20ac2cbc24758c046dc52bdebf74040d8fb43e9c14758c0a013e74deaf740401a057756c14758c0e116e247ebf740402da74e51bf4758c07cad951aebf74040da4ccf05bf4758c08841aa72ebf7404045bea662be4758c0ee821cefe9f740406ffbd467bd4758c017725b11ebf74040fefad7a8bd4758c046521c51ebf740409fdb95a7bd4758c0529e7939ecf7404093a641d1bc4758c069e04735ecf74040abe80fcdbc4758c0929b3cc0eef7404016f88a6ebd4758c050dac0c2eef74040b7d8486dbd4758c03edf60b9eff7404087ca7509bd4758c0f09d3d3cf0f740408db5bfb3bd4758c0312b6fa2f1f740404548ddcebe4758c0a3a4d12ef0f740409ea74b10bf4758c0a300f676f0f7404009e8740fbf4758c03dab1622f1f74040f21b70a7be4758c0142c6920f1f740405d5c99a6be4758c08a8adde3f1f74040507a956bc04758c00708e6e8f1f74040e5396c6cc04758c0d8cb0061f1f7404086764eb3c04758c06d8bd761f1f74040af230ed9c04758c00e277a2af1f740409db58075c14758c08a141450f2f74040
  bbox:
  - -97.1212916
  - 33.9368266
  - -97.1208985
  - 33.9370823
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality
    noted, iteration continues; identity_held: exact-name footprint 184 m from NRHP
    point, larger than nomination quadrangle; awaiting judge'
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 84003148 — Love County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix; stage 4 was judge gate, no file).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed where digitized)

1910 Georgian-mode courthouse, ~75x75 ft quadrangle, three stories counting half-lowered basement, main entries N and W with concrete steps and four Corinthian columns supporting a portico on each, hipped roof with central rounded four-sided cupola (paired small columns, round clocks recessed on four sides). Photo 1 (front facing SE) viewed.

## Match decision

Chosen GERS `71dbfb36-af93-448a-8dab-e52001fe9de4` v2, score 25.0, dist 183.9 m,
area 693.2 m², sources OpenStreetMap, Microsoft ML Buildings. Chosen named 'Love County Courthouse' footprint (score 25.0 name-sim 1.00, 183.9 m from NRHP point, 693.2 m2) over point-in-footprint ML candidate (202.2 m2 at 0 m): nomination 75x75 ft=523 m2 quadrangle plus porticos converges with named footprint; 202 m2 fragment cannot be the courthouse and NRHP point appears displaced ~180 m north. Identity confidence high by exact name; footprint likely includes porticos/additions, identity_held for footprint extent.
Anchor = footprint ring vertex-mean (-97.12108416875, 33.93697026875), never the NRHP point
(-97.12251058499999, 33.938322224000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted 36.36×27.32 m frame on footprint axes (u at -3.0°),
   roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, parapets/cupola
   as documented; lettering not modelled.

5. Judge fix (stage 5): tiered rounded dome replaces plain cone; paired cupola columns on four sides. Oversize/identity footprint (693 vs 523 m2) unchanged — still held. Awaiting independent re-judge; prior HELD scores in JUDGE.md unchanged.

Heights eave 10.6 m / total 19.0 m from nomination form, story
count and photo proportion. Gaps/inference are flagged in held_reason and match
decision above; unseen elevations follow the documented rhythm. Mapillary not
used — NPS text/photos were sufficient.

## Judge reviews

# Judge review — love/84003148 (independent judge, ok2-0/1 tranche)

Scores: 3/3/4/3/2 = 3.00
Verdict: HELD
Largest discrepancy: chosen footprint 693 m2 / 36.4x27.3 m frame is far larger than nomination 75x75 ft (523 m2) quadrangle; model is capped/inset within it, so anchor/footprint extent do not root the building correctly
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass bar mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 summary + NPS photos/sheets in cache-ok2-0/cache-ok2-1 (placeholder/text-only where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, and sculpt.py feature/palette specification (render ignores wall texture, so materials judged from WALL/TEXTURE values).

Hipped roof, N/W four-column porticos, steps, three-story bay rhythm and central cupola with clock discs are recognisable, but cupola cap is a cone rather than rounded dome and paired cupola columns are token shafts. Brick/tan palette is plausible. Regression/detail: openings regular; silhouette defect is dome-vs-cone plus oversize footprint, not window irregularity.

## Final re-judge (separate judge, Oklahoma wave2)

Final scores: 3/3/4/3/2 = 3.00
Verdict: HELD
Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5; pass bar mean>=3.5, none<3, footprint>=3; identity_held flags not upgraded).
Evidence: README evidence/match + prior JUDGE.md vs fresh render of candidate.gltf (stage-5) and sculpt.py palette. Tiered cupola/paired columns now read; 693m2 footprint vs 523m2 quadrangle unchanged (too-big).
