---
nrhp_ref: '12000030'
name: Sioux Theatre
state: iowa
county: Buena Vista
city: Sioux Rapids
address: 218 Main St.
gers_id: e2867860-91b6-47dd-9786-5f6234d7dda8
status: held
held_reason: "Rounded curvilinear corners, recessed off-centre entrance with curved ticket/concession walls and poster cases, asymmetrical front and clay-tile rear differentiation all land, but placement inside the 4,728 m2 merged footprint remains unverified, upper-front windows are denser than the photo's sparse rhythm, and full-height glass-block corner bays overstate the photo's ground-storey corner glass block."
footprint_problem: too-big
lon: -95.15039275
lat: 42.89509225
eave_height_m: 7.6
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000030.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000030.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000030
quality:
  verdict: HELD
  mean: 3.10
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: "Rounded curvilinear corners, recessed off-centre entrance with curved ticket/concession walls and poster cases, asymmetrical front and clay-tile rear differentiation all land, but placement inside the 4,728 m2 merged footprint remains unverified, upper-front windows are denser than the photo's sparse rhythm, and full-height glass-block corner bays overstate the photo's ground-storey corner glass block."
  review_status: "independent re-judge (did not sculpt), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.15039275
  lat: 42.89509225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123 extract
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000009000000c784984baac957c0895fb1868b724540211e8997a7c957c0b16d516683724540699082a790c957c073bc02d193724540ea060abc93c957c0c79bfc169d724540207f69519fc957c0de3eabcc94724540070951bea0c957c0ac1e300f99724540e73922dfa5c957c084f3a9639572454023a0c211a4c957c039268bfb8f724540c784984baac957c0895fb1868b724540
  bbox: [-95.1510315, 42.8946342, -95.1494522, 42.8954201]
publishable: false
---

# 12000030 - Sioux Theatre

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **held, HELD (independent judge 2026-12-31)**.

## Evidence

1946 Art Moderne, Wetherell & Harrison; two-storey T-plan 61x115 ft, broad forward section + long rear auditorium, flat roof, blonde brick forward portion wrapping corners, hollow clay tile rear, curvilinear walls, off-centre east recessed entrance with curved side walls, shallow canopy (c.1990 hip roof atop), glass block, poster cases, curved ticket/concession windows, 2-over-2 windows, cast-stone parapet coping, stretcher course between storeys, no neon sign (removed). Nomination Text read; photos embedded in Text, exterior captions checked.

## Match decision

Index match retained but outline merges theatre parcel/museum buildings: too-big. Model offset NE in uv frame (u along Main St diagonal) to NRHP point area at documented size. **footprintProblem: too-big** (vocab per
`models/INDEX_SCHEMA.md`); sculptor footprint-fit estimate 2.0/5.
Anchor unverified.

## Stages

1. Massing on/against the Overture outline (see `sculpt.py`).
2. Openings/features per evidence above.
3. Materials/refinement: bands/trim, palette wall [0.78, 0.68, 0.5, 1], roof
   [0.35, 0.33, 0.31, 1], accent [0.22, 0.3, 0.36, 1], texture brick. Eave 7.6 m,
   total 8.3 m. Candidate = stage 3, HELD.

## Gaps

Exact rotation/position within merged polygon; curved recess approximated with angled bays; auditorium height estimated.

## Independent judge (2026-12-31, did not sculpt)

Evidence/gaps: Text digitized with photos embedded (primary/south and west elevations viewed); separate Photos PDF not digitized - labelled. Not text-only. Verdict **HELD**, mean 2.70 (massing/roof 3.0, openings/bays 2.5, features 2.5, materials/color 3.5, footprint fit 2.0); footprint_problem: too-big; status: held; publishable: false. Largest discrepancy: Square corners and a protruding entrance bay invert the identity features in the photos/text: curvilinear rounded corners, glass-block corner bays, and an off-centre full-height recessed entrance with curved side walls. The asymmetrical 12-bay primary elevation is simplified to a regular rhythm, blonde brick is carried over the hollow-clay-tile rear, and placement inside the 4,728 m2 merged footprint (anchor = merged-outline mean) is unverified. Fixes: Round the forward corners, recess (not protrude) the entrance with curved ticket/concession walls and poster cases, restore 12-bay asymmetry and glass-block corners, differentiate rear clay tile, and re-anchor on a theatre-only footprint at the documented 61x115 ft T-plan. Regression/detail: T-plan/flat roof/parapet coping/stretcher course and canopy hip are present and regular; silhouette defect is square corners vs documented curvilinear walls. No neon sign correctly (removed). Full review in `JUDGE.md`. No sculpt edits made by judge; index/county README are the coordinator's.

## Stage 5 (2026-12-31, fix per independent JUDGE.md; held pending re-judge)

Forward corners rounded (curvilinear arcs) with tall glass-block corner bays; protruding entrance bay replaced by a true off-centre recessed entrance notch with angled/curved ticket and concession side walls, doors on the recess back wall, poster cases flanking, canopy retained over the recess; primary elevation rebuilt as an asymmetrical 12-bay rhythm (ground/upper bays offset, denser west of entrance); rear auditorium differentiated as hollow clay tile (light trim palette) vs blonde-brick forward section; parapet/coping/stretcher course now follow the rounded/recessed outline. Placement inside the merged footprint remains unverified (too-big). `rounds/stage-5.gltf` saved, `candidate.gltf` = stage 5, `render.png` re-rendered, no-arg `sculpt.py` verified. Status remains **held** pending independent re-judge; scores above are the stage-3 judge scores.
