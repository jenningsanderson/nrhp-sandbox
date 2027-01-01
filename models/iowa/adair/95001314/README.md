---
nrhp_ref: '95001314'
name: Loucks Grove Church
state: iowa
county: Adair
city: Greenfield
address: 7 mi. N of jct. of IA 25 and IA 92, then 3 mi. E and 1.5 mi. N on unnamed co. rd.
gers_id: 5d9c5430-b89b-4065-9f35-d14b11a76992
status: held
held_reason: "Documented proportions now modelled (42'4x32'3 sanctuary, centred west vestibule at the full 31'4.5 peak, three Gothic windows per side, ogee window over west doors, east gable blank), but the model deliberately departs from the south-offset ML outline (wrong-shape, sanctuary wider than the outline) and the ogee ten-pane window/double doors are generic gothic/door forms; west identity face is not visible in the render."
footprint_problem: wrong-shape
lon: -94.39471007
lat: 41.42495063
eave_height_m: 4.9
total_height_m: 9.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001314.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001314.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001314
quality:
  verdict: HELD
  mean: 3.40
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: wrong-shape
  held_reason: "Documented proportions now modelled (42'4x32'3 sanctuary, centred west vestibule at the full 31'4.5 peak, three Gothic windows per side, ogee window over west doors, east gable blank), but the model deliberately departs from the south-offset ML outline (wrong-shape, sanctuary wider than the outline) and the ogee ten-pane window/double doors are generic gothic/door forms; west identity face is not visible in the render."
  review_status: "independent re-judge (did not sculpt), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.39471007
  lat: 41.42495063
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123 extract
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000700000013567435439957c0f62686e464b644407eef2543449957c0f62686e464b644407eef2543449957c0c7a8216063b644409d876e51419957c0c7a8216063b644409d876e51419957c06d0f311466b6444013567435439957c06d0f311466b6444013567435439957c0f62686e464b64440
  bbox: [-94.3948059, 41.4249077, -94.3945999, 41.4249916]
publishable: false
---

# 95001314 - Loucks Grove Church

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **held, HELD (independent judge 2026-12-31)**.

## Evidence

1895, faces west; rectangular 42'4 x 32'3, 31'4.5 high, limestone foundation; west vestibule 16'3 x 6'6 same peak, steep roof peak to 16' sidewalls; white 4-inch lap siding, wood shingles; three Gothic windows N and S (40.5x111 in), ogee-arch ten-pane window over double doors. Photo viewed (tree-obscured white church).

## Match decision

Point-in-footprint: L outline total 15.0x9.1 m = main block + west vestibule; vestibule strip is south-offset in ML polygon. **footprintProblem: wrong-shape** (vocab per
`models/INDEX_SCHEMA.md`); sculptor footprint-fit estimate 3.0/5.
Anchor unverified.

## Stages

1. Massing on/against the Overture outline (see `sculpt.py`).
2. Openings/features per evidence above.
3. Materials/refinement: bands/trim, palette wall [0.92, 0.9, 0.84, 1], roof
   [0.42, 0.36, 0.3, 1], accent [0.3, 0.38, 0.42, 1], texture wood. Eave 4.9 m,
   total 9.55 m. Candidate = stage 3, HELD.

## Gaps

Vestibule centring contradicted by outline; east gable window not documented.

## Independent judge (2026-12-31, did not sculpt)

Evidence/gaps: Text+Photos digitized in cache; description read, exterior photos viewed (tree/snow-obscured west/south views). Verdict **HELD**, mean 3.00 (massing/roof 3.0, openings/bays 3.0, features 2.5, materials/color 3.5, footprint fit 3.0); footprint_problem: wrong-shape; status: held; publishable: false. Largest discrepancy: West vestibule is south-offset in the outline and modelled to an 8.2 m peak, against the documented centred vestibule at the same 31ft4.5in (9.55 m) peak as the sanctuary; sanctuary/vestibule split (9.6 m + 5.4 m) contradicts documented 42ft4in x 32ft3in sanctuary with 16ft3in x 6ft6in vestibule, and an east gable Gothic window is invented (text: three Gothic windows north and south, ogee window over west double doors only). Fixes: Centre the vestibule on the west gable at full peak height with documented proportions, delete the east gable window, and make the ogee ten-pane window/double doors read on the west face. Regression/detail: Three tall Gothic side windows per side are regular and correctly sized; silhouette defect is the lower, offset vestibule roof. White lap siding/wood-shingle palette matches. Full review in `JUDGE.md`. No sculpt edits made by judge; index/county README are the coordinator's.

## Stage 5 (2026-12-31, fix per independent JUDGE.md; held pending re-judge)

Vestibule centred on the west gable at the full documented 31'4.5in (9.55 m) peak; proportions corrected to documented sanctuary 42'4in x 32'3in with vestibule 16'3in wide x 6'6in deep (ML outline's south-offset vestibule strip not followed — footprint wrong-shape); invented east gable Gothic window deleted (east gable now blank); ogee window over west double doors retained on the centred west face; three Gothic windows per side retained. `rounds/stage-5.gltf` saved, `candidate.gltf` = stage 5, `render.png` re-rendered, no-arg `sculpt.py` verified. Status remains **held** pending independent re-judge; scores above are the stage-3 judge scores.
