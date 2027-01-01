---
nrhp_ref: '84001214'
name: Adams-Higgins House
state: iowa
county: Clay
city: Spencer
address: 1215 N. Grand Ave.
gers_id: 4dd4573a-e4f1-48e7-abb7-60644440fce4
status: held
held_reason: "Independent stage-5 re-judge HELD below bar (mean 2.90): portico/balcony present but columns clustered/thin under steep pyramid-like pediment; merged oversize footprint too-big vs 69x43ft documented."
footprint_problem: too-big
lon: -95.14594275
lat: 43.15024269
eave_height_m: 8.6
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84001214.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84001214.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84001214
quality:
  verdict: HELD
  score: 2.90
  mean: 2.90
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.0, materials_color: 3.0, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: too-big
  held_reason: "Independent stage-5 re-judge HELD below bar (mean 2.90): portico/balcony present but columns clustered/thin under steep pyramid-like pediment; merged oversize footprint too-big vs 69x43ft documented."
  review_status: "independent stage-5 re-judge (did not sculpt/fix), 2026-12-31 Iowa W3-1 held"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.14594275
  lat: 43.15024269
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000009000000d8abd91459c957c024f7cf2e3a9345403e2fcb8d58c957c077f52a323a9345402cf2eb8758c957c0847b0a25389345409f8ec70c54c957c0b42db94038934540ed87331a54c957c040a8e6cd3c934540b651f8c756c957c09fb01fbd3c934540aa3011ca56c957c004d2b47a3d93454008477f1e59c957c08d599b6b3d934540d8abd91459c957c024f7cf2e3a934540
  bbox: [-95.14606475830078, 43.150150299072266, -95.145751953125, 43.15031433105469]
publishable: false

---

# 84001214 - Adams-Higgins House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with nomination
evidence. No generic generator, no photo textures. Index/county README are
the coordinator's; not touched here. Status: **held** - stage-5 fix held pending independent re-judge; prior independent judge redo 2026-12-31 Iowa W3-1, mean 2.70, HELD (see JUDGE.md).

## Evidence

Section 7: 1884 house, 1912 neoclassical remodel; rectangular 69x43 ft overall, 56x34 ft core; two-storey classical portico with pediment, balcony, four fluted Ionic columns, tall square piers, high porch deck; pergola extensions: porte cochere north, sun porch south; square-cut east bay; north exterior chimney, stair windows, gabled/jerkinhead/hipped dormers, broad eaves, brackets/modillions; orientation to Grand Avenue east; 1917-18 playhouse behind (west). Photos: white clapboard, east portico, hipped roof, dormers.

## Match decision

Assigned 4dd4573a kept as house (assumptive, 16 m from NRHP point on Grand Ave): 394.5 m2 L-outline 25.1x17.9 m exceeds 69x43 ft (21x13.1 m) overall and merges rear/playhouse mass; documented core modelled inside it, east front on outline east edge. South candidate f31abda2 (121.4 m2) taken as playhouse, not modelled. footprint_problem wrong-shape. Anchor = footprint ring vertex-mean (-95.14594275, 43.15024269), unverified;
never the NRHP locator point. **footprint_problem: wrong-shape** (single
INDEX_SCHEMA vocabulary value).

## Stages

1. Massing/roof on footprint scale per evidence above.
2. Openings/features: regular windows/doors only, no irregular overlap.
3. Materials/refinement: bands/trim/chimney/dormers as evidenced; candidate.
4. Judge gate: HELD (see JUDGE.md).
5. Stage-5 fix (2026-12-31, held pending independent re-judge): portico rebuilt - four full-spread Ionic columns (r0.42) on tall square piers, shallower pediment, balcony slab/top rails/balusters; square-cut east bay added; windows/dormer sash regularised as solid panels; chimneys warm brick-brown not near-black. Footprint too-big unchanged.

## Palette / heights

Wall [0.9, 0.87, 0.79, 1], roof [0.34, 0.32, 0.3, 1], accent [0.22, 0.26, 0.32, 1], texture clapboard
(baseColorFactor written). Eave 8.6 m, total 12.4 m.

## Gaps

Playhouse scoped out; dormer types regularised; north/south porch extents compressed to outline.

## Independent Re-Judge — stage 5

Independent re-judge (did not sculpt/fix), 2026-12-31 Iowa W3-1 held. Candidate verified identical to `rounds/stage-5.gltf` by SHA-256; `render.png` newer than candidate/stage-5 (fresh, stage-5 labelled), no rebuild needed. Evidence: README + NPS cache text/photos (cache-first, never Overpass). Scores: massing/roof 3.0, openings/bays 3.0, features 3.0, materials/color 3.0, footprint fit 2.5; mean 2.90. Pass bar mean>=3.5, none<3, fit>=3: **HELD**. footprint_problem: too-big. publishable: false.

Render vs Section 7/photos: white clapboard two-storey house, hipped roof, dormers, warm-brick chimneys, east two-storey portico with balcony, square bay and sun-porch/porte-cochere masses present; windows now solid regular panels. Deductions: four Ionic columns still read clustered/thin at render angle, pediment steep/pyramid-like not shallow classical, overall mass bulky. Footprint L-outline 25.1x17.9m exceeds documented 69x43ft and merges rear/playhouse mass: too-big, fit 2.5. Next: spread/thicken columns, flatten pediment, reduce mass to documented core.
