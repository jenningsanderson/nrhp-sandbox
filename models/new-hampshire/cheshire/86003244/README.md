---
nrhp_ref: 86003244
name: Aldworth Manor
state: new-hampshire
county: cheshire
city: Harrisville
address: On hill above IP-14, N side of Chesham-Harrisville Rd.
gers_id: 58f5ae85-fac6-4fdd-84d7-903e0c93b54a
overture_version: 4
status: finished
lon: -72.115332765
lat: 42.94990871
eave_height_m: 7.4
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86003244.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86003244.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86003244
sculpt: sculpt.py
anchor:
  lon: -72.115332765
  lat: 42.94990871
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000006d718dcf640752c03e7b2e5393794540bb3ce7b8640752c0fcb9b255937945400e0d3098640752c0c2db831090794540f3dab6395f0752c06962708390794540b130444e5f0752c05cdc909092794540f84f3750600752c03e67c17a927945404c659b65600752c0ccd3b9a294794540463536855f0752c0964a2eb5947945409a4a9a9a5f0752c0d1b8cbd996794540939e33b3600752c089c44ec2967945404cd8c8bf600752c0dc604d0a9879454070ce88d25e0752c0590c683398794540b2bd16f45e0752c033e25d899b794540aac65c63610752c0287c5b559b794540ce12094b610752c09ab33ee598794540fd063763620752c053bfc1cd98794540aa4df795620752c026b8a2de9d794540f629221e640752c07a88ebbd9d79454003efe4d3630752c0b9beb44d9679454032e312ec640752c072ca3736967945406d718dcf640752c03e7b2e5393794540
  bbox:
  - -72.1155348
  - 42.949709
  - -72.1151625
  - 42.9501303
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86003244 — Aldworth Manor

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (nomination Text read; Photos PDF viewed)

1908 stucco Italianate manor (house moved from Worcester, MA, covered in stucco
with classical columns, pantile roofs, loggias). T plan: monumental 2-story south
crosspiece facing Mount Monadnock, long 3-story north shank, pronounced
overhanging hipped roofs on elaborate wooden brackets. South facade: pair of
pavilions, each single window in recessed arch (1st) and paired windows framed by
engaged wooden columns with bracketed window boxes (2nd), framing a double-story
recessed porch with tetrastyle paired-column colonnade, first floor glazed
c.1968. West entrance loggia of four Tuscan columns; east glassed-in porch with
open balcony above; 1962-63 one-story concrete-block NE wing. Photos viewed:
south elevation (arched recess, paired upper windows, glazed porch bays, balcony
lattice rail, pantile hip, small chimneys), distant south view, garden house,
carriage house (separate contributing buildings, not modelled — matched main
house only).

## Match decision

Confident, identity_held: false. GERS `58f5ae85-fac6-4fdd-84d7-903e0c93b54a` v4,
score 36.1, dist 3.9 m, area 897.0 m², Microsoft ML Buildings; T-shaped outline
matches described plan. Next candidate 75.5 m / 239.6 m² rejected (too far, too
small for the manor). Anchor = footprint ring vertex-mean
(-72.115332765, 42.94990871), never the NRHP point.

## Model / stages / palette / heights

1. Massing: south crosspiece 27.2×15.0 m h7.4 hip to 9.6; north shank
   12.6×30.5 m h10.2 hip to 12.2; west loggia strip; east porch block;
   one-story NE wing h3.6 — decomposition of the footprint outline.
2. Openings/features: south pavilion arched recesses + paired windows, glazed
   porch bays, paired tetrastyle columns, balcony rail, west loggia columns/door,
   east porch/balcony windows, three storeys of regular sash on north shank.
3. Refinement: stucco string bands, eave brackets (south/west/east), bracketed
   window boxes, engaged columns, balcony slab, steps, four chimneys.
   Palette: cream stucco, terracotta pantile, dark sash.
Heights: south eave 7.4 m / total 12.2 m from nomination storeys + photo
proportion; Overture ML height 5.65 m not used. Mapillary not used — NPS
text/photos sufficient.

## Judge reviews

# Judge review — 86003244 Aldworth Manor
Judge agent: 319c4a5d-81fa-4754-8bf3-9c615fc16828
Final scores: 4/4/4/4/4 = 4.0
Verdict: PASS
Largest discrepancy: Recess south porch behind pavilions and project pavilions slightly to match photo depth.
footprintProblem: none
T-plan with 2-story south crosspiece, 3-story north shank, overhanging pantile hips and brackets matches nomination/photo.
South pavilions with arched recesses, paired upper windows, engaged columns/window boxes, tetrastyle porch and balcony rail are well captured.
West Tuscan loggia, east porch/balcony, NE one-story wing, regular shank sash and four chimneys present.
Cream stucco/terracotta palette correct; porch is on facade plane rather than truly recessed. Confident T footprint at 3.9 m.
