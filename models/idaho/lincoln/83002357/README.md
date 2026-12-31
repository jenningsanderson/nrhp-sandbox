---
nrhp_ref: '83002357'
name: Arambarri, Galo, Boarding House
state: idaho
county: lincoln
city: Shoshone
address: 109 N. Greenwood St.
gers_id: 684eea99-836e-461a-9183-27ce9a547c87
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.4055765
lat: 42.937733
eave_height_m: 4.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002357.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002357.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002357
sculpt: sculpt.py
anchor:
  lon: -114.4055765
  lat: 42.937733
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ca5356d3f5995cc055dff94509784540cf108e59f6995cc01424b6bb077845405fb7088cf5995cc09df3531c07784540ca5356d3f5995cc044dc9c4a06784540cba145b6f3995cc0042159c004784540bf27d6a9f2995cc08597e0d407784540bed9e6c6f4995cc096ce87670978454059fad005f5995cc0ae2afbae08784540ca5356d3f5995cc055dff94509784540
  bbox:
  - -114.405661
  - 42.937645
  - -114.405436
  - 42.937787
footprint_problem: wrong-shape
publishable: false
quality:
  verdict: HELD
  score: 2.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 83002357 — Arambarri, Galo, Boarding House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings/features),
`stage-3.gltf` (materials/refinement, judged), `stage-5.gltf` (judge fix,
= candidate). No stage-4 (judge gate). Status held: below pass bar,
awaiting independent re-judge.

## Evidence (Section 7 read; Photos viewed)

Section 7 + photo from southeast viewed: 1.5-story lava-rock boarding house approx 31x60 ft, narrow gable wall to street, shingled gable roof wide eaves, three shallow gable dormers each with two double-hung windows (plain sash), shiplap dormers/gables above stone walls, two display windows with mezzanine panes flanking high recessed entrance, two sash in front gable, no first-floor windows south wall, five symmetrically spaced low windows north wall with curved heads, rear door + two windows + two gable windows.

## Match decision

Chosen GERS 684eea99-836e-461a-9183-27ce9a547c87 v2, score 24.9, dist 15.1 m, area 163.5 m2, Overture 2026-12-16.0. Nearest footprint 15.1 m (assumptive <=25 m), score 24.9; irregular 164 m2 outline wrong-shape vs documented 172 m2 rectangle; modelled at documented size inside extents, flagged in held reason.
Anchor = footprint ring vertex-mean (-114.4055765, 42.937733), never the NRHP point
(-114.40556080699997, 42.93751594100007).
Footprint problem: wrong-shape.

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at -20°,
   see sculpt.py), roof/tower massing per nomination.
2. Openings/features: plain sash/arch/shop/door openings at documented
   counts and bay rhythm; no X/star fan geometry, no lettering, no statue.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, dormers and
   documented features seated/grounded; wall baseColorFactor set to the
   documented wall colour (not beige).

Heights eave 4.6 m / total 8.3 m from nomination form,
documented dimensions and photo proportion.
Wall [0.33, 0.29, 0.25, 1], roof [0.27, 0.24, 0.21, 1], accent [0.08, 0.11, 0.14, 1], texture stone.
Gaps: Assumptive match; sign lettering omitted; dormer windows plain sash pairs.

## Judge reviews

Independent judge (did not sculpt): scores massing/openings/features/
materials/footprint 3/4/3/3/2 = 3.00, verdict HELD (pass bar mean >= 3.5, none < 3,
footprint >= 3). Largest discrepancy: Assumptive wrong-shape footprint; dormers oversized and light, shopfront generic, lava-stone identity weak under light trim, chimney unseated-looking.
footprintProblem: wrong-shape

## Stage 5 fix (2026-12-31)

Shifted massing east inside outline extents; smaller seated dormers; shopfront with mezzanine band, stone piers and recessed entry frame; darker lava wall with stone course bands and corner quoins, shiplap gable triangles (documented) explaining light gable; chimney seated lower on ridge. Match remains assumptive - held.
Regression check: documented opening counts/bay rhythm retained, plain
sash/arch openings (no X/star), no lettering/statue, all added geometry
grounded/seated, wall baseColorFactor documented colour (not beige).
Awaiting independent re-judge; no new scores claimed.

## Stage 6 fix (2026-12-31, after HELD stage-5 judge 4/3/4/3/2 = 3.20)

Shiplap dormers and gables now read light against darker lava-rock walls and roof: dormer walls/gables and main gables in light shiplap material, documented pair of sash per dormer, shiplap/stone junction band. Wrong-shape irregular footprint unchanged; documented rectangle kept.
footprintProblem: wrong-shape. Candidate equals `rounds/stage-6.gltf`; no judge scores claimed for this stage, awaiting independent re-judge.
