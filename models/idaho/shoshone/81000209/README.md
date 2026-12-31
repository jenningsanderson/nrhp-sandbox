---
nrhp_ref: '81000209'
name: Wallace Carnegie Library
state: idaho
county: shoshone
city: Wallace
address: City Park
gers_id: 9d27c48d-3ed1-4706-9d7b-4f7b2ba8b1ec
overture_version: 2
status: finished
held_reason: null
lon: -115.92609603333334
lat: 47.47420386666666
eave_height_m: 7.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000209.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000209.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000209
sculpt: sculpt.py
anchor:
  lon: -115.92609603333334
  lat: 47.47420386666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000006000000d2d9136e43fb5cc0c1d0d9b8b4bc4740d542249e47fb5cc0d912a8b4b4bc4740e1630b9c47fb5cc0cfd2bab2b0bc4740a1d9756f45fb5cc08e113fb5b0bc4740defafa6b43fb5cc04c50c3b7b0bc4740d2d9136e43fb5cc0c1d0d9b8b4bc4740
  bbox:
  - -115.9262462
  - 47.4741424
  - -115.9259901
  - 47.4742652
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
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

# 81000209 — Wallace Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, Stage-5 fix).
Status held: Stage-5 fix applied, awaiting independent re-judge. JUDGE.md unchanged.

## Evidence (Section 7 read; Photos PDF viewed)

1911 Carnegie library: porticoed five-bay neo-classical brick rectangular prism, low-pitched hipped roof, single elevated story over high rusticated basement, rectangular double-hung basement sash under concrete water table, quoined brick window surrounds and pilaster strips, gabled Ionic portico with pillar and capitals flanking double-door entrance at top of concrete steps, entablature, pediment with anthemia and cartouche. Photo: symmetrical five-bay front, central portico and wide stair, tall sash windows, basement windows.

## Match decision

REJECTED point-in-footprint candidate (score 90, 2162.8 m2, 57x47 m) as merged school/city-park block, wrong building. Chosen named candidate 'Wallace Public Library' score 47.1, dist 11.4 m, area 259.9 m2, 19.2x13.5 m, name+size convergence.
Anchor = footprint ring vertex-mean (-115.92609603333334, 47.47420386666666), never the NRHP point
(-115.92637129299999, 47.474322405000066).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.2x13.5 m form on footprint axes
   (u at 0°, see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, signs/features
   as documented; lettering not modelled.

Heights eave 6.0 m / total 7.6 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.66, 0.5, 0.4, 1], roof [0.42, 0.4, 0.38, 1], accent [0.85, 0.8, 0.7, 1], texture brick.
Gaps: Side/rear bay rhythm from five-bay front and text; cartouche/anthemia simplified. Mapillary not used — NPS/SHPO text and photos were sufficient.

## Stage-5 fix (2026-12-30)

Stage-5 fix: Prism inset to 18.0x12.6 m in outline with taller 7.4 m eave and steeper hip to 9.2 m; larger open portico (6.4 m wide, r=0.42 m columns on landing, entablature beams, pediment with cartouche and seated anthemia) and wide 5.2 m stair; rusticated basement bands, water table, segmented quoined corner strips, deeper brick wall colour, plain dark sash. FOOTPRINTS/anchor unchanged. Verified no-arg `sculpt.py` run; `candidate.gltf` copied to `rounds/stage-5.gltf`. Status remains held pending independent re-judge.

## Judge reviews

# Independent judge — 81000209 — Wallace Carnegie Library

Independent critical judge (did not sculpt this model). Rendered stage-3
(`rounds/stage-3.gltf`) from four rotations (azimuth 45/135/225/315) and
compared against Section 7 text and nomination photos in
`cache-tranche2-4` (Idaho SHPO form/photos for 100007007, whose NPS PDFs are
not digitized), plus the match record in README/sculpt.py. Painter ordering
and untextured wall base colour in the render obscure some openings/materials,
so opening counts and WALL/ROOF/ACCENT/TEXTURE were also read from sculpt.py
geometry. Category order: massing/roof, openings/bays, features,
materials/color, footprint fit. Pass bar: mean>=3.5, none<3, footprint>=3;
merged/assumptive footprints capped at footprint<=2.

Scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: 19.2m-wide/6.0m-eave prism is far wider and lower than the photo's five-bay front proportion, hip roof is nearly flat, and the Ionic portico/pediment and wide stair are undersized against the facade.
footprintProblem: none — named 'Wallace Public Library' outline, score 47.1 at 11.4m, 19.2x13.5m/259.9m2 after rejecting 2162.8m2 merged block; width/height proportion nevertheless contradicts photo

Five-bay front (four tall sash + central double door), basement sash under water-table band, columns, steps and cartouche block are present; rusticated basement, quoined surrounds (full-height corner strips instead), entablature/anthemia are weak and brick is pale tan.

## Final (stage-5 independent re-judge, 2026-12-30)

Independent re-judge (did not sculpt): rendered `rounds/stage-5.gltf` from
four rotations (azimuth 45/135/225/315) and compared against Section 7 /
SHPO text and nomination photos in `cache-tranche2-4`, plus README/sculpt.py
match record; painter ordering/untextured wall colour obscure some
openings, so counts/materials also read from sculpt.py geometry.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit. PASS = mean>=3.5, none<3, footprint>=3;
merged/unsure/too-small footprints capped at footprint<=2.

Final scores: 4/4/4/3/3 = 3.60
Verdict: PASS
Largest discrepancy: Inset 18.0x12.6 m prism with 7.4 m eave / 9.2 m hip, larger open Ionic portico (6.4 m, r=0.42 m columns), wide 5.2 m stair, rusticated basement bands, water table, segmented quoins, entablature, cartouche/anthemia and deeper brick now match the five-bay photo proportion; remaining gap is plain brick/roof material and portico/stair protruding beyond the outline front.
footprintProblem: none — named 'Wallace Public Library' outline, score 47.1 at 11.4 m, 19.2x13.5 m/259.9 m2 after rejecting 2162.8 m2 merged block; portico/stair protrude, footprint 3; no cap
Regression: No regression vs stage-3 (3/4/3/3/3): massing/features improved; mean>=3.5, none<3, footprint>=3.
