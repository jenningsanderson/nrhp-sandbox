---
nrhp_ref: '02001601'
name: Taft, Stephen Harris, House
state: iowa
county: Humboldt
city: Humboldt
address: 809 First Ave. N
gers_id: fcbb526f-5b93-4aea-b211-9fd6b5954092
status: held
held_reason: "independent re-judge mean 3.10; footprint too-small (9.4 m vs documented 11.6 m width, north wing outside outline) so footprint fit 2.5 fails gate; see JUDGE.md"
footprint_problem: too-small
lon: -94.2198266
lat: 42.72190865
eave_height_m: 6.9
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001601.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001601.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001601
quality:
  verdict: HELD
  score: 3.10
  mean: 3.10
  scores: {massing_roof: 3.0, openings_bays: 3.5, features: 3.0, materials_color: 3.5, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: too-small
  held_reason: "independent re-judge mean 3.10; footprint too-small (9.4 m vs documented 11.6 m width, north wing outside outline) so footprint fit 2.5 fails gate; see JUDGE.md"
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-4 stage-5 HELD mean 3.10 (prior stage-3 2.70); see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.2198266
  lat: 42.72190865
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000500000008de358d128e57c0d2c034b1655c454027cf06aa108e57c09c37a9c3655c45403307f7b9108e57c041b22550695c45401416269d128e57c0773bb13d695c454008de358d128e57c0d2c034b1655c4540
  bbox: [-94.2198861, 42.7218534, -94.2197671, 42.7219639]
publishable: false
---

# 02001601 - Taft, Stephen Harris, House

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

1864, 2.5-storey gable-front house approx 38x40 ft, north wing 22x24 ft (summer kitchen), open south front porch, cedar clapboard south facade, coursed irregular limestone other sides+wing, 9 curved-top south windows (4+4+1 under peak), 9-ft curved-top centred door, east 4+1 rectangular windows, west 1+2 plus enclosed entry, north 6, wing windows/doors, cedar shingle roof, 3 remaining brick chimneys, 3-window shed dormer west third floor. Photos confirm white gable front, porch, stone sides.

## Match decision

Top candidate kept with flag: 9.4x12.2 m vs documented 11.6x12.2 m main block (depth exact, width ML-narrow), 20.4 m from NRHP point, south-front axis correct; north wing absent from outline so footprint too-small. Neighbouring candidates are other houses / merged L shapes not matching 38x40 + wing. **footprint_problem: too-small**. Anchor unverified
(footprint ring vertex-mean, never NRHP point).

## Stages

1. Massing on footprint outline (see sculpt.py `massing`).
2. Openings/features: regular rectangular/arch openings, doors, porch/portico per evidence.
3. Materials/refinement: bands/cornice/parapet/trim, palette below. Candidate = stage 3; independent judge HELD mean 2.70, see JUDGE.md.

## Palette / heights

Wall [0.78, 0.72, 0.62, 1] (baseColorFactor set, texture stone), roof [0.42, 0.34, 0.26, 1],
accent [0.2, 0.24, 0.28, 1]. Eave 6.9 m, total 10.2 m
(documented size / photo proportion).

## Gaps

- Wing height/roof from text+photos; south clapboard vs stone sides approximated by trim banding (single wall material).
- Silhouette checked against photos: no statue/spire/cupola added where none documented.

## Independent judge (2026-12-31, did not sculpt)

HELD, mean 2.70 (massing/roof 3.0, openings/bays 3.5, features 2.0, materials/color 2.5, footprint fit 2.5); footprint_problem `too-small`; publishable false. Full critique/fixes in `JUDGE.md`.

## Stage-5 fix (2026-12-31)

All three brick chimneys seated into roof slopes at reduced 0.6 m width (wing chimney embedded from z=4.9 through wing slope, no longer floating); angled bay windows added flanking front door (front+angled regular windows, roof caps); porch roof hipped; white cedar-clapboard south front + gable differentiated in light trim material from limestone sides/wing. Footprint_problem `too-small` retained. Candidate = `rounds/stage-5.gltf`; regular windows, `baseColorFactor` materials; render refreshed. Scores above were the stage-3 judge scores; superseded by the independent re-judge below.

## Independent re-judge (2026-12-31, Iowa W2-4 stage 5, did not sculpt)

HELD, mean 3.10 (massing/roof 3.0, openings/bays 3.5, features 3.0, materials/color 3.5, footprint fit 2.5); prior stage-3 mean 2.70; footprint_problem `too-small`; status `held`, publishable false. Stage-5 fix verified: all three chimneys now seated into roof slopes at reduced width (wing chimney no longer floating), angled bay windows flank the front door, porch roof hipped, white cedar-clapboard south front/gable differentiated from limestone sides/wing. Largest discrepancy remains footprint/massing: model main block 9.4 m wide vs documented 38 ft (11.6 m) and the 22x24 ft north wing is modelled outside the outline, so footprint fit stays 2.5 (too-small) and fails the >=3 gate regardless of mean. Porch roof reads oversize in render and partly obscures the new bays. Full critique/fixes in `JUDGE.md`.
