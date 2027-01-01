---
nrhp_ref: '100004428'
name: Boughton, Lemuel C. and Mary (Vaughn), House
state: iowa
county: Cherokee
city: Cherokee
address: 736 W. Cedar St.
gers_id: 74d58aa4-1a88-44a2-87e2-40af70b65bc0
status: held
held_reason: "independent re-judge stage-5 mean 2.90 below pass bar; footprint_problem: too-small (fit 2.0); see JUDGE.md"
footprint_problem: too-small
lon: -95.5600465
lat: 42.752028
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004428.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004428.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004428
quality:
  verdict: HELD
  score: 2.90
  mean: 2.90
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.0, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-small
  held_reason: "independent re-judge stage-5 mean 2.90 below pass bar; footprint_problem: too-small (fit 2.0); see JUDGE.md"
  review_status: "independent re-judge (did not sculpt), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.5600465
  lat: 42.752028
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000500000068588cbad6e357c007d3307c44604540388600e0d8e357c007d3307c44604540388600e0d8e357c01bda006c4060454068588cbad6e357c01bda006c4060454068588cbad6e357c007d3307c44604540
  bbox: [-95.560112, 42.751966, -95.559981, 42.75209]
publishable: false
---

# 100004428 - Boughton, Lemuel C. and Mary (Vaughn), House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **held** (independent re-judge stage-5 HELD mean 2.90; see JUDGE.md). Nomination Text PDF digitized in cache (Photos PDF not digitized; photographs embedded in Text PDF, Section 7 read in detail); Mapillary not needed.

## Evidence (nomination description read; photos viewed)

1891 two-storey frame Queen Anne: main section 28x28 ft, gabled projections over two-storey three-sided bay windows on south (front) and east, 1.5-storey rear wing 16x28 ft with hipped roof/centre gable, wraparound front porch 36 ft across projecting 12 ft with low hipped roof and massive rock-faced concrete-block posts/piers, clapboard with imbricated shingle band between storeys and in gable fields, cottage windows on bays, concrete-block foundation, complex composition-shingle roof, pyramidal main roof.

## Match decision

Top candidate kept (NE corner W. Cedar/N. 8th, point on west edge) but plain 10.7x13.7 m rectangle is shorter than documented porch+main+rear-wing depth (~17 m) and omits bays/porch: footprint_problem too-small. Model compresses rear wing to fit outline, bays/porch as documented. Anchor unverified (vertex-mean).

## Stages

1. Massing on footprint outline (see sculpt.py `massing`).
2. Openings/features: regular rectangular/arch openings, doors, porch/portico per evidence.
3. Materials/refinement: bands/cornice/parapet/trim, palette below. Candidate = stage 5, held pending re-judge (stage 4 = judge gate, no geometry).

## Palette / heights

Wall [0.85, 0.82, 0.72, 1] (baseColorFactor set, texture clapboard), roof [0.32, 0.3, 0.29, 1],
accent [0.25, 0.32, 0.36, 1]. Eave 6.6 m, total 10.2 m
(documented size / photo proportion).

## Gaps

- Secondary elevations regularised where nomination/photos are silent; no
  statue/spire/cupola added where none documented (silhouette checked).
- Independent judge 2026-12-31: HELD mean 2.90 (massing 3.0, openings 3.0, features 3.0, materials 3.5, footprint 2.0); footprint_problem: too-small. See JUDGE.md.

## Independent judge (2026-12-31, did not sculpt)

HELD mean 2.90; scores massing/openings/features/materials/footprint = 3.0/3.0/3.0/3.5/2.0; footprint_problem: too-small. Pyramidal main roof, gabled south/east bays, wraparound porch on massive posts and rear wing are all attempted and the front composition is recognisable against the nomination photo, but the porch roof oversails/detaches at the left in render, bay cottage windows are oversized dark slabs, and the imbricated shingle band/gable fields are only a token stripe. Largest discrepancy: porch-roof geometry and compressed depth. Fix: Seat the low hipped porch roof on its posts/piers across the full 36 ft front, shrink bay windows, make shingle band/gable fields legible, restore rear-wing depth if footprint is redrawn. Full review in JUDGE.md.

## Stage-5 fix (held pending re-judge)

Stage-5 fix (2026-12-31, held pending re-judge): low hipped porch roof seated on a trim entablature over its posts across the full front (overhang cut, east wrap porch roof added); bay cottage windows shrunk to regular 1.05 m with 0.55 m side lights on angled bay faces; imbricated shingle band made legible (deeper offset) plus shingle frieze and south/east gable shingle fields; rear wing depth partly restored (to v=7.6). Candidate = stage 5 (`rounds/stage-5.gltf`), render refreshed; status held (footprint_problem too-small unchanged), publishable false, awaiting independent re-judge. Judge scores above are the stage-3 scores, not re-scored.

## Independent re-judge — stage 5 (2026-12-31, did not sculpt)

HELD mean 2.90 (prior stage-3 2.90); scores massing/openings/features/materials/footprint = 3.5/3.0/3.0/3.0/2.0; status `held`, footprint_problem: `too-small`, publishable: false. Stage-5 seats the low hipped porch roof on an entablature across the full front with east wrap, shrinks bay cottage windows, and makes the shingle band/gable fields legible; pyramidal main roof, gabled south/east bays and rear wing remain recognisable against the front photo. Largest discrepancy: the 10.7x13.7 m outline still compresses documented porch+main+rear-wing depth (~17 m), and the now-legible shingle band/frieze/gable fields are dark blue-grey whereas the photo shows pale cream shingles matching the clapboard — a materials regression; porch posts still do not read as massive rock-faced concrete-block piers. Fix: Redraw footprint to full porch/main/rear-wing depth (mapping task); recolor imbricated shingle band/gable fields pale cream; make porch piers/posts massive rock-faced block with capitals; keep bay windows at shrunk regular size. Full review in JUDGE.md.
