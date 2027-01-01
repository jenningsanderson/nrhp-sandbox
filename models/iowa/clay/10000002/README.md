---
nrhp_ref: '10000002'
name: Spencer High School and Auditorium
state: iowa
county: Clay
city: Spencer
address: 104 E. 4th St.
gers_id: 7f7fa961-6e41-43f8-9760-64638a7f53d8
status: held
held_reason: "Independent stage-5 re-judge HELD below bar (mean 2.80), text-only: split masses/two-tone brick present but Art Deco stone auditorium centre, entrances and raised parapet not legible; merged footprint too-big."
footprint_problem: too-big
lon: -95.1429912
lat: 43.14329935
eave_height_m: 12.5
total_height_m: 13.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000002.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000002.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000002
quality:
  verdict: HELD
  score: 2.80
  mean: 2.80
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 2.5, materials_color: 3.0, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: "Independent stage-5 re-judge HELD below bar (mean 2.80), text-only: split masses/two-tone brick present but Art Deco stone auditorium centre, entrances and raised parapet not legible; merged footprint too-big."
  review_status: "independent stage-5 re-judge (did not sculpt/fix), 2026-12-31 Iowa W3-1 held"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.1429912
  lat: 43.14329935
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000500000067ef8cb62ac957c0eec1b52451924540e39f635122c957c0be2374e1519245406bdf92d222c957c0d007701f5e924540f02ebc372bc957c000a6b1625d92454067ef8cb62ac957c0eec1b52451924540
  bbox: [-95.14326477050781, 43.14310073852539, -95.14270782470703, 43.143497467041016]
publishable: false

---

# 10000002 - Spencer High School and Auditorium

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Status: **held** - stage-5 fix held pending independent re-judge; prior independent judge redo 2026-12-31 Iowa W3-1, mean 2.40, HELD (see JUDGE.md).

## Evidence

Section 7: 1914 school three-storey flat roof brick, symmetrical, nine bays north, centre section jutting north, two north entrances, stone belt courses, two-tone brick (deep purple first floor, brown above), centre parapet raised. 1937 Art Deco auditorium east of school, 111x92 ft, three-storey stone+brick, stone centre entrance brought forward, three sets of north doors, shields/swags, tall east window pairs. 1967 gym south of auditorium, windowless (not modelled as historic). Photos PDF not digitized (placeholder only); photo captions in text.

## Match decision

REASSIGNED within candidates: assigned 2e9124f1 (811.7 m2, 20x43 m strip south, point-in) does not match school-west/auditorium-east north-front composition and sits south across the playground gap; chosen 7f7fa961 (1725 m2, 44x44 m north block) spans the combined north frontage. Its 44 m depth exceeds auditorium 111 ft (33.8 m), so model depth capped at 36 m inside outline: footprint_problem too-big. Coordinator must update index GERS/version/anchor. Anchor = footprint ring vertex-mean (-95.1429912, 43.14329935), unverified;
never the NRHP locator point. **footprint_problem: too-big** (single
INDEX_SCHEMA vocabulary value).

## Stages

1. Massing/roof on footprint scale per evidence above.
2. Openings/features: regular windows/doors only, no irregular overlap.
3. Materials/refinement: bands/trim/chimney/dormers as evidenced; candidate.
4. Judge gate: HELD (see JUDGE.md).
5. Stage-5 fix (2026-12-31, held pending independent re-judge): split school-west/auditorium-east masses with recessed link and separate roofs/parapets; school centre jut with raised parapet and two north entrances on it, regular nine-bay north front; auditorium stone centre brought forward with three door sets, sign band and flanking shields; two-tone brick (deep-purple first floor, brown above); east tall window pairs; depth capped at documented auditorium 111 ft. Footprint too-big unchanged (merged outline).

## Palette / heights

Wall [0.5, 0.3, 0.22, 1], roof [0.28, 0.27, 0.26, 1], accent [0.2, 0.25, 0.32, 1], texture brick
(baseColorFactor written). Eave 12.5 m, total 13.3 m.

## Gaps

No digitized photos; bay counts south/west/east regularised from text; school/auditorium split at outline centre estimated.

## Independent Re-Judge — stage 5

Independent re-judge (did not sculpt/fix), 2026-12-31 Iowa W3-1 held. Candidate verified identical to `rounds/stage-5.gltf` by SHA-256; `render.png` newer than candidate/stage-5 (fresh, stage-5 labelled), no rebuild needed. Evidence: README + NPS cache text/photos (cache-first, never Overpass). Scores: massing/roof 3.0, openings/bays 3.0, features 2.5, materials/color 3.0, footprint fit 2.5; mean 2.80. Pass bar mean>=3.5, none<3, fit>=3: **HELD**. footprint_problem: too-big. publishable: false.

Render vs Section 7 (photos not digitized): school-west/auditorium-east split, flat roofs, belt courses, regular bays and deep-purple first floor/brown above now read. Deductions: both masses still near-identical brick slabs; stone Art Deco auditorium centre/three door sets/shields/sign and school centre jut/two entrances/raised parapet are on far north face and barely legible, auditorium not stone-differentiated. Footprint merged 44m-depth outline vs documented 111ft auditorium: too-big, fit 2.5. Next: differentiate auditorium stone, strengthen north-front features, verify split/depth.
