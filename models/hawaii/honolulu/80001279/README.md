---
nrhp_ref: 80001279
name: Linekona School
state: hawaii
county: Honolulu
city: Honolulu
address: Victoria and Beretania Sts.
gers_id: a707587e-3e79-4de3-9ee6-187b5a3be901
overture_version: 1
status: held
held_reason: "independent re-judge HELD mean 3.30 (<3.5); portico/facade and roof-slab detail below bar; name-mismatch only on footprint"
footprint_problem: none
lon: -157.84783207499999
lat: 21.3045599375
eave_height_m: 8.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80001279.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80001279.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80001279
  materials_status: text+photos fetched cache-first and read/viewed
quality:
  verdict: HELD
  mean: 3.30
  scores: {massing_roof: 3.0, openings_bays: 3.0, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_problem: none
  held_reason: "independent re-judge HELD mean 3.30 (<3.5); portico/facade and roof-slab detail below bar; name-mismatch only on footprint"
  review_status: "independent re-judge after stage-5 fix (rejudge-4.json); see JUDGE.md"
  evidence_label: "photo-reviewed"
sculpt: sculpt.py
anchor:
  lon: -157.84783207499999
  lat: 21.3045599375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 01030000000100000009000000ef95d46421bb63c018004ffffe4d354042bfa55222bb63c0dbad1ba5014e35407465ab2623bb63c0433a3c84f14d3540dd89a3bc20bb63c02f2af3a0ea4d3540c63368e81fbb63c01a9c2dc5fa4d35408aa251cb20bb63c0c6d9194bfd4d3540ec70cf4e21bb63c00cd98a47f34d3540361488e821bb63c0897e6dfdf44d3540ef95d46421bb63c018004ffffe4d3540
  bbox: [-157.8480409, 21.3043614, -157.847645, 21.3047126]
publishable: false
---

# 80001279 - Linekona School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; FOOTPRINTS literal with GERS id, Overture version 1,
and lon/lat outline). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement
= candidate). Rendered `render.png` and compared with nomination evidence.
No generic generator, no photo textures, JUDGE.md present (independent judge, stage 3).
Index/county README are the coordinator's; not touched here.

## Evidence

1908 H.L. Kerr Linekona School: two-story concrete-block building tinted/shaped to imitate blue lava rock, Georgian/Romanesque Revival, T/U plan in footprint, symmetrical facade, single-story semicircular portico on four Tuscan columns with balustraded flat roof and semicircular steps, single-story end wings, double-hung sash (flat arches 1st story, round arches 2nd), raised foundation, bracketed metal cornice with balustrade, galvanized-iron hipped roofs. Frame classroom buildings makai excluded. Photos: front from NW + frame classrooms viewed (Photos PDF pp.1-6 of 20).

## Match

Score 90.0, NRHP point in footprint a707587e (808 m2); OSM name 'Academy Garden Apts' contradicts nomination, but footprint shape (33 m bar + two 18 m wings, U/T plan) converges with described T-shaped school at Victoria/Beretania, so name treated as OSM error/reuse and footprint accepted, flagged held.

## Stages

1. Massing: footprint-rooted body/roof form as documented (see sculpt.py `_massing`).
2. Openings/features: documented doors/windows/porch/tower features (`_openings`).
3. Materials/refinement: bands, brackets/rails/columns, palette (`_materials`).

## Palette / heights

Eave 8.6 m, total 11.0 m. Wall [0.42, 0.36, 0.32, 1], roof [0.55, 0.58, 0.56, 1],
accent [0.16, 0.18, 0.2, 1], texture ashlar (colours from nomination text;
photos B/W).

## Gaps

Which bar is auditorium base vs two-story head inferred from footprint+photo (south bar modelled two-story, wings one-story per text); portico placed on south face centre; exact bay counts approximated from photo; colour from text (blue lava-rock tint), photos B/W.

## Stage 5 fix round (2026-12-30, pending independent re-judge)

Prior independent judge (JUDGE.md, stage 3): mean 2.60, verdict
HELD. Walls darkened to blue lava-rock block [0.21,0.26,0.34] (wall colour lives in facade texture; flat render shows default tan); wings lowered to true single story (eave 4.3 m, hip ridge 5.9 m); full semicircular portico: 4 Tuscan columns r0.26, entablature disc r3.95, balustrade chords on arc, 3 semicircular steps; regular sash rhythm (flat-arch/sash 1st, round-arch 2nd, centred arch), wing side entries with modillion brackets, raised foundation on bar and wings, bracketed cornice + roof balustrade both sides.

Regression/detail pass: windows regular with fine muntins (no X-muntin or
irregular complexity), silhouette details checked against nomination
Text Section 7 and Photos (cache) before editing. Build verified:
`uv run python sculpt.py` exit 0, writes candidate.gltf; rendered with
pipeline/render_gltf_png.py and viewed; saved as rounds/stage-5.gltf.
No final verdict/score set here — independent re-judge follows.
