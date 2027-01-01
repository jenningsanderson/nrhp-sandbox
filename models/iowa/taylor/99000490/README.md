---
nrhp_ref: '99000490'
name: Lenox Round Barn
state: iowa
county: Taylor
city: Bedford
address: 1001 Pollock Blvd.
gers_id: 5e0cdbc3-5bfd-46b2-84aa-9cd6a4913f40
status: finished
held_reason: null
footprint_problem: none
lon: -94.72899935
lat: 40.67772738
eave_height_m: 6.0
total_height_m: 16.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000490.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000490.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000490
quality:
  verdict: PASS
  score: 4.20
  mean: 4.20
  scores: {massing_roof: 4.5, openings_bays: 3.5, features: 4.0, materials_color: 4.0, footprint_fit: 5.0}
  footprint_fit: 5.0
  footprint_problem: none
  held_reason: null
  review_status: "independent judge (did not sculpt), 2026-12-31 stage-3; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.72899935
  lat: 40.67772738
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000014000000bd44ab49a6ae57c002959636c1564440ab9102b0a6ae57c026f5aff6c1564440990c6c3aa7ae57c043f4b578c25644400f3dced9a7ae57c079d965aec256444045acb47ba8ae57c01fa80991c25644406ee3aa0da9ae57c08b5efc23c25644404a0a2c80a9ae57c0df76fc72c1564440c1c760c5a9ae57c03866d993c0564440975fbcd5a9ae57c04b61399dbf564440a35291afa9ae57c004594fadbe56444097be7c57a9ae57c0d4c045ddbd564440d9deb8d6a8ae57c0994c7045bd564440b0a7c244a8ae57c0b1321af9bc564440b6f468aaa7ae57c0f3f395f6bc5644402d9e3017a7ae57c0c9d00c3dbd5644408d1c339aa6ae57c08dccc8c5bd564440c3499a3fa6ae57c087ad3484be564440fec00b11a6ae57c02dbe5763bf564440f29f2413a6ae57c06289624dc0564440bd44ab49a6ae57c002959636c1564440
  bbox: [-94.7291159, 40.6776417, -94.7288859, 40.6778162]
publishable: true
---

# 99000490 - Lenox Round Barn

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **finished** (independent judge PASS mean 4.20; see JUDGE.md). Nomination Text+Photos PDFs digitized, in cache, read/viewed; Mapillary not needed.

## Evidence (nomination description read; photos viewed)

ca.1905-07 true round barn, moved/reassembled 1998 on Taylor County Historical Museum grounds: 201 ft 7 in circumference, 64 ft diameter, 55 ft high, clear-span conical roof, 20 ft diameter cupola with vertical windows, lightning rod through round wooden ball, centre drive with large rolling doors at each end, red-cedar shingle roof, painted yellow with dark green trim. Photos: low cylindrical board wall with small square windows, steep conical roof, round cupola.

## Match decision

Top candidate kept: Overture name exactly 'Lenox Round Barn', agricultural/barn, 19.4 m diameter vs documented 64 ft (19.5 m). footprint_problem: none. Anchor unverified (vertex-mean).

## Stages

1. Massing on footprint outline (see sculpt.py `massing`).
2. Openings/features: regular rectangular/arch openings, doors, porch/portico per evidence.
3. Materials/refinement: bands/cornice/parapet/trim, palette below. Candidate = stage 3, held pending judge.

## Palette / heights

Wall [0.85, 0.68, 0.28, 1] (baseColorFactor set, texture wood), roof [0.45, 0.36, 0.28, 1],
accent [0.12, 0.28, 0.2, 1]. Eave 6.0 m, total 16.8 m
(documented size / photo proportion).

## Gaps

- Secondary elevations regularised where nomination/photos are silent; no
  statue/spire/cupola added where none documented (silhouette checked).
- Independent judge 2026-12-31: PASS mean 4.20 (massing 4.5, openings 3.5, features 4.0, materials 4.0, footprint 5.0); footprint_problem: none. See JUDGE.md.

## Independent judge (2026-12-31, did not sculpt)

PASS mean 4.20; scores massing/openings/features/materials/footprint = 4.5/3.5/4.0/4.0/5.0; footprint_problem: none. True-round plan, steep clear-span conical roof, 20 ft cupola with vertical windows and lightning rod, yellow walls/dark-green trim and small square windows all read against Section 7 (64 ft diameter, 55 ft high; model 19.4 m / 16.8 m). Largest discrepancy: the large rolling centre-drive door renders as an irregular green scribble rather than a regular rectangular door; roof is browner than red-cedar shingle. Fix: Optional polish: regularise rolling-door geometry/trim; redden roof. Not required for pass. Full review in JUDGE.md.
