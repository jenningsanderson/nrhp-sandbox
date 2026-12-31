---
nrhp_ref: '82002512'
name: Aitken Barn
state: idaho
county: idaho
city: Riggins
address: SW of Riggins on US 95
gers_id: b62b45cb-828a-4600-955b-98d8edcf10db
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.3298060117647
lat: 45.40787280000001
eave_height_m: 6.8
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82002512.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82002512.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82002512
sculpt: sculpt.py
anchor:
  lon: -116.3298060117647
  lat: 45.40787280000001
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001200000021e7fd7f1c155dc04e20915b38b44640a968acfd1d155dc0b36f383d39b44640ba432f481f155dc0151450f234b44640a4839ac61b155dc07b9d79de32b4464022abb6f619155dc0c92654cb31b44640ffa95db818155dc01456cfee35b446400b6c843419155dc03e31a13836b44640b12083cb19155dc0682c504134b446409f84e3431a155dc0d3c89d8834b44640c3b986191a155dc080828b1535b44640e630a9eb1a155dc08b44b29135b446408dce9e701b155dc027e19dd733b44640f2d82a1c1c155dc0806e1e3d34b44640f8c610001c155dc09e3f129b34b4464063bf828f1c155dc056d5cbef34b4464069965f611c155dc05088258a35b44640c1ad16331d155dc05b4a4c0636b4464021e7fd7f1c155dc04e20915b38b44640
  bbox:
  - -116.3300343
  - 45.4077696
  - -116.3296338
  - 45.4079968
footprint_problem: wrong-shape
publishable: false
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82002512 — Aitken Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, judged), `stage-5.gltf` (judge fix,
= candidate). No stage-4 (judge gate). Status held: below pass bar,
awaiting independent re-judge.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photo from southwest viewed: rectangular balloon-frame barn on basilica plan, one-story lean-tos either side of two-story central section elongated and hip-roofed at rear, clerestory hayloft wall with three small square windows, lean-to stall walls unfenestrated with solid secondary doors, boxed hay hood over shed-roofed wagon porch at main entrance, rectangular cupola with front-facing gables and slatted sides centered on ridge.

## Match decision

Chosen GERS b62b45cb-828a-4600-955b-98d8edcf10db v4, score 37.5, dist 2.5 m, area 278.8 m2, Overture 2026-12-16.0. Score 37.5, dist 2.5 m; 279 m2 irregular 17-vertex outline is wrong-shape (merged/notched) vs rectangular basilica plan; central block + lean-tos placed inside extents.
Anchor = footprint ring vertex-mean (-116.3298060117647, 45.40787280000001), never the NRHP point
(-116.32983730699999, 45.40795844400003).
Footprint problem: wrong-shape.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -21°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: plain sash/arch/shop/door openings at documented
   counts and bay rhythm; no X/star fan geometry, no lettering, no statue.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers and
   documented features seated/grounded; wall baseColorFactor set to the
   documented wall colour (not beige).

Heights eave 6.8 m / total 11.5 m from nomination form,
documented dimensions and photo proportion.
Wall [0.83, 0.81, 0.75, 1], roof [0.30, 0.28, 0.26, 1], accent [0.07, 0.09, 0.11, 1], texture clapboard.
Gaps: Weathered wood colour from photo; rear hip approximated; sign lettering not modelled.

## Judge reviews

Independent judge (did not sculpt): scores massing/openings/features/
materials/footprint 3/3/3/3/2 = 2.80, verdict HELD (pass bar mean >= 3.5, none < 3,
footprint >= 3). Largest discrepancy: Wrong-shape merged footprint; central gable/hip roof seam stepped, lean-to roofs overshoot clerestory, hay hood a floating box, cupola in light trim, wagon-porch columns thin, wood too pale.
footprintProblem: wrong-shape

## Stage 5 fix (2026-12-31)

Aligned gable/hip ridge heights and overhangs so rear hip meets gable cleanly; lowered lean-to roofs with small overhang below clerestory; hay hood given side cheeks, beam and thick grounded posts; cupola in weathered wood; darker weathered-wood wall; massing shrunk inside outline extents. Footprint remains wrong-shape - held.
Regression check: documented opening counts/bay rhythm retained, plain
sash/arch openings (no X/star), no lettering/statue, all added geometry
grounded/seated, wall baseColorFactor documented colour (not beige).
Awaiting independent re-judge; no new scores claimed.

## Stage 6 fix (2026-12-31, after HELD stage-5 judge 4/3/4/3/2 = 3.20)

Walls changed from tan to weathered white boards with dark shingle roof; clerestory square windows added on both basilica sides; cupola enlarged, centred and slatted on both sides. Wrong-shape irregular footprint unchanged; rectangular basilica plan kept inside extents.
footprintProblem: wrong-shape. Candidate equals `rounds/stage-6.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.
