---
nrhp_ref: '100004429'
name: Seaman, Roy C. and Lena (Johnson), House
state: iowa
county: Cherokee
city: Cherokee
address: 400 Magnetic Ave.
gers_id: 9f6c9c63-13eb-412b-96ee-e2b712a5b4d6
status: held
held_reason: "independent re-judge stage-5 mean 2.90 below pass bar; footprint_problem: too-big (fit 2.0); see JUDGE.md"
footprint_problem: too-big
lon: -95.54411967
lat: 42.75325567
eave_height_m: 3.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004429.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004429.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004429
quality:
  verdict: HELD
  score: 2.90
  mean: 2.90
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 2.5, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: "independent re-judge stage-5 mean 2.90 below pass bar; footprint_problem: too-big (fit 2.0); see JUDGE.md"
  review_status: "independent re-judge (did not sculpt), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.54411967
  lat: 42.75325567
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000007000000a7406667d1e257c0481971016860454036cd3b4ed1e257c06a87bf266b604540be4eeacbd2e257c0dbfae93f6b604540051555bfd2e257c0ab4203b16c604540cf85915ed4e257c01cb62dca6c604540f8325184d4e257c02a00c63368604540a7406667d1e257c04819710168604540
  bbox: [-95.544221, 42.753174, -95.544025, 42.75332]
publishable: false
---

# 100004429 - Seaman, Roy C. and Lena (Johnson), House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **held** (independent re-judge stage-5 HELD mean 2.90; see JUDGE.md). Nomination Text PDF digitized in cache (Photos PDF not digitized; photographs embedded in Text PDF, Section 7 read in detail); Mapillary not needed.

## Evidence (nomination description read; photos viewed)

ca.1913 1.5-storey frame Craftsman bungalow, 32x36 ft, 9x32 ft full-width south front porch under broad moderately pitched side-gabled roof, broad shed dormers north and south effectively making two storeys, decorative rafter tails, stone-veneered porch piers/railing and prominent west exterior stone chimney, multi-light-over-single sash, central south door flanked by picture window west and tripartite window east, 10x10 ft second-storey east sleeping porch over open carport with battered stone piers, rock-faced concrete-block foundation, narrow clapboard.

## Match decision

Top candidate kept: house at NE corner Magnetic/Roosevelt, NRHP point at the corner SW of the building, outline immediately east/north-east; but 16.0x16.1 m / 206 m2 outline merges house with east garage/sleeping-porch mass beyond documented 36 ft + 10 ft sleeping porch EW and 32+9 ft NS: footprint_problem too-big. Model built to documented dimensions within the south/west part of the outline. Anchor unverified (vertex-mean).

## Stages

1. Massing on footprint outline (see sculpt.py `massing`).
2. Openings/features: regular rectangular/arch openings, doors, porch/portico per evidence.
3. Materials/refinement: bands/cornice/parapet/trim, palette below. Candidate = stage 5, held pending re-judge (stage 4 = judge gate, no geometry).

## Palette / heights

Wall [0.66, 0.56, 0.4, 1] (baseColorFactor set, texture clapboard), roof [0.3, 0.28, 0.26, 1],
accent [0.2, 0.26, 0.24, 1]. Eave 3.8 m, total 7.6 m
(documented size / photo proportion).

## Gaps

- Secondary elevations regularised where nomination/photos are silent; no
  statue/spire/cupola added where none documented (silhouette checked).
- Independent judge 2026-12-31: HELD mean 2.90 (massing 3.5, openings 3.0, features 3.0, materials 3.0, footprint 2.0); footprint_problem: too-big. See JUDGE.md.

## Independent judge (2026-12-31, did not sculpt)

HELD mean 2.90; scores massing/openings/features/materials/footprint = 3.5/3.0/3.0/3.0/2.0; footprint_problem: too-big. Broad side-gabled roof over full-width south porch, broad shed dormers north/south, east sleeping porch over carport piers and west stone chimney give the right Craftsman silhouette. Largest discrepancy: porch/dormer roof planes merge into one heavy dark mass, stone veneer/piers and rafter tails are token, chimney cap is a green slab, and picture/tripartite windows are oversized dark slabs; wall color is paler than the nomination photos suggest. Fix: Separate porch roof plane from main slope, legible stone piers/chimney (drop green cap), rafter tails, regular multi-light-over-single sash, verify wall color from photos. Full review in JUDGE.md.

## Stage-5 fix (held pending re-judge)

Stage-5 fix (2026-12-31, held pending re-judge): porch roof plane lowered/separated from main slope with trim fascia and porch rafter tails; dormer fascias added and main overhang cut so dormer/porch planes read separately; stone porch piers widened with caps, stone courses on west chimney and porch base, green chimney cap replaced with stone cap; eave rafter tails enlarged; picture/tripartite windows rebuilt as regular pairs/triples and other windows regularised to 0.95 m multi-light-over-single proportions; wall baseColorFactor deepened to [0.66, 0.56, 0.4, 1] per photos. Candidate = stage 5 (`rounds/stage-5.gltf`), render refreshed; status held (footprint_problem too-big unchanged), publishable false, awaiting independent re-judge. Judge scores above are the stage-3 scores, not re-scored.

## Independent re-judge — stage 5 (2026-12-31, did not sculpt)

HELD mean 2.90 (prior stage-3 2.90); scores massing/openings/features/materials/footprint = 3.5/3.0/3.5/2.5/2.0; status `held`, footprint_problem: `too-big`, publishable: false. Stage-5 separates porch/dormer/main roof planes with fascias, enlarges rafter tails, widens stone porch piers, adds stone courses and a stone chimney cap (green slab removed), and regularises picture/tripartite windows; broad side gable, shed dormers, east sleeping porch over carport piers and west chimney give the right Craftsman silhouette. Largest discrepancy: footprint and color — the 16.0x16.1 m / 206 m2 outline merges house with east garage mass beyond documented dims, and walls are tan/brown whereas nomination photos show deep red/burgundy clapboard with white trim, grey-brown roof and multicolour fieldstone; model roof is near-black and stonework pale cream slabs. Fix: Redraw footprint excluding the east garage mass (mapping task); recolor walls deep red/burgundy with white trim, roof grey-brown, porch/chimney fieldstone tones; keep separated roof planes and regular multi-light-over-single sash. Full review in JUDGE.md.
