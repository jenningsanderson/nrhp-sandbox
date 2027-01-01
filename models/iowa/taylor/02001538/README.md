---
nrhp_ref: '02001538'
name: Lenox Hotel
state: iowa
county: Taylor
city: Lenox
address: 114 S. Main St.
gers_id: f5a88845-4d1e-4e00-9b7b-364b7753b388
status: held
held_reason: "independent re-judge mean 3.20; porch piers overcorrected to full height and centre ground window overlaps door; outline notch wrong-shape; see JUDGE.md"
footprint_problem: wrong-shape
lon: -94.55933718
lat: 40.8810574
eave_height_m: 11.6
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001538.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001538.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001538
quality:
  verdict: HELD
  score: 3.20
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: wrong-shape
  held_reason: "independent re-judge mean 3.20; porch piers overcorrected to full height and centre ground window overlaps door; outline notch wrong-shape; see JUDGE.md"
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-4 stage-5 HELD mean 3.20 (prior stage-3 3.20); see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.55933718
  lat: 40.8810574
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 5
  footprint_wkb_hex: 010300000001000000070000003f4c67ccc9a357c0bda19520c870444090211164cea357c07c0e2c47c8704440b49bcf6fcea357c030f31dfcc47044404aa99553cca357c0fb3b80eac470444003cc214ecca357c035c4c25ac6704440e6481dd3c9a357c0ac0eca45c67044403f4c67ccc9a357c0bda19520c8704440
  bbox: [-94.5594749, 40.8810094, -94.5591918, 40.881112]
publishable: false
---

# 02001538 - Lenox Hotel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (judge-fix round = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **held** (independent re-judge stage 5, see below) (stage-3 independent judge 2026-12-31 HELD, see JUDGE.md; stage-5 fix re-judged below). Nomination
Text+Photos PDFs digitized, downloaded sequentially paced to cache and
read/viewed; Mapillary not needed (photos sufficient).

## Evidence (nomination description read; photos viewed)

1915-16, three-storey brick masonry hotel with full lower level, first level raised 3.5 ft, set back 13 ft 2 in for one-storey raised concrete/brick entry porch with symmetrical end steps, second-floor front balcony full width, large double-hung windows approx 10 ft on centre all sides, lobby 20x32 ft full width, 1960s one-storey rear addition/garage. Photos: west front 3 bays, flat parapet, porch+balcony, tall sash.

## Match decision

Top candidate kept: southern of two stacked Main-St blocks (northern is Tremont Lodge per nomination), 23.6 m deep east from Main St x 11 m wide matching lobby width/3-bay front; south-east notch in outline = wrong-shape, modelled as rectangular main block with rear addition noted. **footprint_problem: wrong-shape**. Anchor unverified
(footprint ring vertex-mean, never NRHP point).

## Stages

1. Massing on footprint outline (see sculpt.py `massing`).
2. Openings/features: regular rectangular/arch openings, doors, porch/portico per evidence.
3. Materials/refinement: bands/cornice/parapet/trim, palette below. Candidate = stage 3; independent judge HELD mean 3.20, see JUDGE.md.

## Palette / heights

Wall [0.58, 0.34, 0.26, 1] (baseColorFactor set, texture brick), roof [0.3, 0.29, 0.28, 1],
accent [0.17, 0.21, 0.25, 1]. Eave 11.6 m, total 12.2 m
(documented size / photo proportion).

## Gaps

- Rear addition simplified; balcony railing regularised.
- Silhouette checked against photos: no statue/spire/cupola added where none documented.

## Independent judge (2026-12-31, did not sculpt)

HELD, mean 3.20 (massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0); footprint_problem `wrong-shape`; publishable false. Full critique/fixes in `JUDGE.md`.

## Stage-5 fix (2026-12-31)

Brick porch piers with trim base/cap replace thin columns (end steps kept); balcony railing returned along both sides; side elevations reduced 7 to 5 regular bays; 1960s rear addition tucked behind SE of main block aligned to south wall with regular windows. West front axis kept. Footprint_problem `wrong-shape` retained. Candidate = `rounds/stage-5.gltf`; regular windows, `baseColorFactor` materials; render refreshed. Scores above were the stage-3 judge scores; superseded by the independent re-judge below.

## Independent re-judge (2026-12-31, Iowa W2-4 stage 5, did not sculpt)

HELD, mean 3.20 (massing/roof 3.5, openings/bays 3.0, features 3.0, materials/color 3.5, footprint fit 3.0); prior stage-3 mean 3.20; footprint_problem `wrong-shape`; status `held`, publishable false. Stage-5 partly verified: side elevations reduced 7 to 5 regular bays, balcony railing returned along both sides, end steps kept, 1960s rear addition tucked behind the south-east of the main block, west front axis kept. Largest discrepancy: brick porch piers were overcorrected to full height (1.15-4.55 m) whereas the photo shows low brick piers/partial-height wall with urns and thin white columns above supporting the balcony; the west ground-floor centre window (v=0.3, 1.5-4.3 m) overlaps the centre door at the same position. Mean unchanged from stage 3. Full critique/fixes in `JUDGE.md`.
