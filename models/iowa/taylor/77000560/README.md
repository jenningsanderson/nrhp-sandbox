---
nrhp_ref: '77000560'
name: Bedford House
state: iowa
county: Taylor
city: Bedford
address: 306 Main St.
gers_id: a29f8ce7-4dbb-4337-8dd8-12241f4bae8a
status: held
held_reason: "independent re-judge mean 3.30; footprint one-of-several (1877 front block only, wings outside outline) so footprint fit 2.5 fails gate; see JUDGE.md"
footprint_problem: one-of-several
lon: -94.72041508
lat: 40.66781127
eave_height_m: 10.6
total_height_m: 11.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000560.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000560.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000560
quality:
  verdict: HELD
  score: 3.30
  mean: 3.30
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 2.5}
  footprint_fit: 2.5
  footprint_problem: one-of-several
  held_reason: "independent re-judge mean 3.30; footprint one-of-several (1877 front block only, wings outside outline) so footprint fit 2.5 fails gate; see JUDGE.md"
  review_status: "independent re-judge (did not sculpt), 2026-12-31 Iowa W2-4 stage-5 HELD mean 3.30 (prior stage-3 3.20); see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.72041508
  lat: 40.66781127
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000070000006232b0e91cae57c02c3295d97b554440aa0f24ef1cae57c0c2b52451795544403aed84f219ae57c04b3d0b4279554440bd6f7ced19ae57c0c76c24647b554440f26899fb1aae57c044ea2c697b5544405da9c2fa1aae57c0323784cf7b5544406232b0e91cae57c02c3295d97b554440
  bbox: [-94.720516, 40.667763, -94.7203325, 40.6678421]
publishable: false
---

# 77000560 - Bedford House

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

Hotel Garland/Bedford House: three phases 1857 (2-storey rear, stuccoed), 1877 (3-storey front on Main St), 1910 (3-storey rear); locally made brick, flat roofs, segmental-arched windows, front symmetrical 7 bays, centre door with fanlight/sidelight, five-bay wooden porch on six round columns, 2/2 windows with flat concrete hoods, pressed-tin cornice on brackets with central panel and low ornamental balustrade. Photos confirm 3-storey brick front, porch, cornice.

## Match decision

Top candidate kept as front block: 2.0 m from NRHP point, 15.5x8.7 m matching 7-bay front; rear wings are separate/absent footprints south, hence one-of-several. Southern candidate a9f5da2f is a rear wing, not the Main-St front. **footprint_problem: one-of-several**. Anchor unverified
(footprint ring vertex-mean, never NRHP point).

## Stages

1. Massing on footprint outline (see sculpt.py `massing`).
2. Openings/features: regular rectangular/arch openings, doors, porch/portico per evidence.
3. Materials/refinement: bands/cornice/parapet/trim, palette below. Candidate = stage 3; independent judge HELD mean 3.20, see JUDGE.md.

## Palette / heights

Wall [0.6, 0.36, 0.27, 1] (baseColorFactor set, texture brick), roof [0.31, 0.3, 0.29, 1],
accent [0.18, 0.22, 0.26, 1]. Eave 10.6 m, total 11.3 m
(documented size / photo proportion).

## Gaps

- Rear wing split (1857 vs 1910) simplified to two masses; fanlight as disc.
- Silhouette checked against photos: no statue/spire/cupola added where none documented.

## Independent judge (2026-12-31, did not sculpt)

HELD, mean 3.20 (massing/roof 3.0, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5); footprint_problem `one-of-several`; publishable false. Full critique/fixes in `JUDGE.md`.

## Stage-5 fix (2026-12-31)

Flipped composition 180 degrees: 1877 7-bay front/porch SOUTH to Main St (regular bays, centre door/fanlight, six porch columns, cornice/balustrade south), 1910 3-storey wing north-west and 1857 2-storey wing north-east (north-photo left/right order), 1857 stucco differentiated in light trim material on north/east faces, wing windows regular per floor. Footprint_problem `one-of-several` retained. Candidate = `rounds/stage-5.gltf`; regular windows, `baseColorFactor` materials; render refreshed. Scores above were the stage-3 judge scores; superseded by the independent re-judge below.

## Independent re-judge (2026-12-31, Iowa W2-4 stage 5, did not sculpt)

HELD, mean 3.30 (massing/roof 3.5, openings/bays 3.5, features 3.5, materials/color 3.5, footprint fit 2.5); prior stage-3 mean 3.20; footprint_problem `one-of-several`; status `held`, publishable false. Stage-5 flip verified: 1877 seven-bay front/porch now faces SOUTH to Main St (centre door/fanlight, six porch columns, pressed-tin cornice panel/balustrade south), 1910 three-storey wing north-west and 1857 two-storey wing north-east preserving the north-photo left/right order, 1857 stucco differentiated in light material. Largest discrepancy: footprint is the front block only with both wings modelled outside it (one-of-several, footprint fit 2.5, gate fail); 1857 stucco east face is a blank wall and the rear external stairs in the north photo are missing. Full critique/fixes in `JUDGE.md`.
