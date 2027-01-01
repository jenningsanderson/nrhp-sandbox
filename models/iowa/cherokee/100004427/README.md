---
nrhp_ref: '100004427'
name: Gillette, Guy M. and Rose (Freeman), House
state: iowa
county: Cherokee
city: Cherokee
address: 111 N. 11th St.
gers_id: 382e4026-f44d-48d2-a55d-8bde5eea313f
status: held
held_reason: "independent re-judge stage-5 mean 3.20 below pass bar; footprint_problem: too-big (fit 2.0); see JUDGE.md"
footprint_problem: too-big
lon: -95.5648325
lat: 42.7504885
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004427.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004427.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004427
quality:
  verdict: HELD
  score: 3.20
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.5, materials_color: 4.0, footprint_fit: 2.0}
  footprint_fit: 2.0
  footprint_problem: too-big
  held_reason: "independent re-judge stage-5 mean 3.20 below pass bar; footprint_problem: too-big (fit 2.0); see JUDGE.md"
  review_status: "independent re-judge (did not sculpt), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.5648325
  lat: 42.7504885
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000006ad95a5f24e457c03e3c4b90116045407ac2120f28e457c03e3c4b90116045407ac2120f28e457c0ed4960730e6045406ad95a5f24e457c0ed4960730e6045406ad95a5f24e457c03e3c4b9011604540
  bbox: [-95.564945, 42.750441, -95.56472, 42.750536]
publishable: false
---

# 100004427 - Gillette, Guy M. and Rose (Freeman), House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos. No generic generator, no photo textures. Index/county README are the
coordinator's; not touched here. Status: **held** (independent re-judge stage-5 HELD mean 3.20; see JUDGE.md). Nomination Text PDF digitized in cache (Photos PDF not digitized; photographs are embedded in the Text PDF and were viewed there); Mapillary not needed.

## Evidence (nomination description read; photos viewed)

ca.1898 two-storey frame vernacular Queen Anne, modified pinwheel plan: pyramidal-roofed SE section, gable-roofed north section/projections, hip-roofed west/southwest section, one-storey enclosed porch across east front wrapping SE corner, one-storey gabled carport on north with Doric posts/dentilled entablature, granite ashlar foundation, white imitation lap siding, dark shutters in photos, cottage window with leaded upper sash on east, paired/tripled 1/1 windows, corbelled brick chimney on north slope. Assessor overall 44 ft EW x 31 ft NS incl. projections.

## Match decision

Top candidate kept (point in footprint, SW corner of N. 11th/W. Willow) but outline is a plain 18.4x10.5 m rectangle vs documented 13.4x9.45 m pinwheel with porch/carport: footprint_problem too-big. Model built to documented dimensions centred on anchor, porch east and carport north as documented. Anchor unverified (vertex-mean).

## Stages

1. Massing on footprint outline (see sculpt.py `massing`).
2. Openings/features: regular rectangular/arch openings, doors, porch/portico per evidence.
3. Materials/refinement: bands/cornice/parapet/trim, palette below. Candidate = stage 5, held pending re-judge (stage 4 = judge gate, no geometry).

## Palette / heights

Wall [0.92, 0.91, 0.87, 1] (baseColorFactor set, texture clapboard), roof [0.35, 0.33, 0.32, 1],
accent [0.16, 0.18, 0.2, 1]. Eave 6.4 m, total 9.6 m
(documented size / photo proportion).

## Gaps

- Secondary elevations regularised where nomination/photos are silent; no
  statue/spire/cupola added where none documented (silhouette checked).
- Independent judge 2026-12-31: HELD mean 3.00 (massing 3.0, openings 3.0, features 3.0, materials 4.0, footprint 2.0); footprint_problem: too-big. See JUDGE.md.

## Independent judge (2026-12-31, did not sculpt)

HELD mean 3.00; scores massing/openings/features/materials/footprint = 3.0/3.0/3.0/4.0/2.0; footprint_problem: too-big. White two-storey Queen Anne massing, enclosed east porch, north carport, chimneys and granite foundation are present, but the modified pinwheel (central hip + gabled wings/bays, pyramidal SE section) collapses into one dominant steep gable roof; windows are oversized black slabs, cottage/leaded window and dark shutters not legible. Largest discrepancy: roof/massing simplification plus footprint. Fix: Rebuild pinwheel roof: central hip, pyramidal SE section, gabled north/west wings at lower pitch; shrink windows to paired/tripled 1/1 proportions; add shutters. Full review in JUDGE.md.

## Stage-5 fix (held pending re-judge)

Stage-5 fix (2026-12-31, held pending re-judge): pinwheel roof rebuilt — central hip under-roof at lower pitch, pyramidal SE section, gabled north wing and gabled west wing (full-width dominant gable removed); windows shrunk to regular paired 1/1 proportions (0.95-1.15 m wide) with dark shutters on main elevations; porch windows regularised. Candidate = stage 5 (`rounds/stage-5.gltf`), render refreshed; status held (footprint_problem too-big unchanged), publishable false, awaiting independent re-judge. Judge scores above are the stage-3 scores, not re-scored.

## Independent re-judge — stage 5 (2026-12-31, did not sculpt)

HELD mean 3.20 (prior stage-3 3.00); scores massing/openings/features/materials/footprint = 3.5/3.0/3.5/4.0/2.0; status `held`, footprint_problem: `too-big`, publishable: false. Stage-5 pinwheel rebuild is legible — central hip under-roof, pyramidal SE section, gabled north/west wings, enclosed east porch wrapping the SE corner, north carport, chimneys, white siding and dark shutters (confirmed in nomination photos) — so massing/features improve. Largest discrepancy remains the footprint plus openings: the plain 18.4x10.5 m outline vs documented 44x31 ft (13.4x9.45 m) pinwheel, and window+shutter units still merge into oversized black slabs without the photo's white trim separation; cottage/leaded window is not legible and overlapping dark roof planes are steeper/heavier than the photo. Fix: Redraw footprint to the documented pinwheel (mapping task; model already built to documented dims); separate glazing from shutters with white trim and shrink glazing to paired/tripled 1/1 proportions; lower/clarify roof pitches; make cottage/leaded upper sash legible. Full review in JUDGE.md.
