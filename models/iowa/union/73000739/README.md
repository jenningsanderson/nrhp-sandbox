---
nrhp_ref: '73000739'
name: Chicago, Burlington and Quincy Railroad-Creston Station
state: iowa
county: Union
city: Creston
address: 200 W. Adams St.
gers_id: 6bbdf839-b864-4007-9f77-7a0d24ed7c3e
status: finished
held_reason: null
footprint_problem: none
lon: -94.36254140
lat: 41.05705390
eave_height_m: 8.6
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000739.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000739.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000739
quality:
  verdict: PASS
  mean: 3.60
  scores: {massing_roof: 3.5, openings_bays: 3, features: 3.5, materials_color: 4, footprint_fit: 4}
  footprint_problem: none
  held_reason: null
  review_status: "independent re-judge 2026-12-31 (did not sculpt) stage-5 PASS mean 3.60 (prior stage-3 HELD 3.30)"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -94.36254140
  lat: 41.05705390
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w12 extract
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000500000035a1ffd42e9757c0721cd36e4f874440a1d634ef389757c066e4e25e4f874440e397b0ec389757c0867fc7a64b87444077627bd22e9757c092b7b7b64b87444035a1ffd42e9757c0721cd36e4f874440
  bbox: [-94.36285, 41.0569962, -94.3622328, 41.0571116]
publishable: true
---

# 73000739 - Chicago, Burlington and Quincy Railroad-Creston Station

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; clean final script). Rounds saved in `rounds/stage-1.gltf`
(massing), `stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos where digitized. No generic generator, no photo textures.
Index/county README are the coordinator's; not touched here.
Status: **finished** (independent re-judge 2026-12-31, stage-5 mean 3.60, PASS; prior stage-3 HELD 3.30; see JUDGE.md). Mapillary not used (nomination text/photos sufficient, or photos not digitized and text detailed for 07000347).

## Evidence (nomination description read; photos viewed where digitized)

1899 CB&Q depot, 173 ft (52.7 m) long x 53 ft (16.2 m) to ridge per nomination; footprint 51.8x12.5 m, point-in, axis E-W along tracks (south front in photo). Cut-stone base to sills, St Louis pressed brick, stone courses, heavy copper cornice, semi-glazed red tile roof broken by six dormers. Photo: 2 tall floors, arched ground openings, rectangular upper sash, steep hipped tile roof, 3 gabled dormers on track front (6 total), projecting bay/dormer rhythm. No tower/statue.

## Match decision

Top candidate kept: point-in-footprint, 51.8 m length vs documented 173 ft (52.7 m), E-W axis along tracks, 200 W Adams. No reassignment. **footprint_problem: none** (prose in held_reason).
Anchor = footprint ring vertex-mean (-94.36254140, 41.05705390),
unverified, never the NRHP point.

## Stages

1. Massing/roof on footprint outline (see sculpt.py `massing`).
2. Openings/features: regular rectangular/arch/gothic openings per evidence,
   bay rhythm regularised where elevations unphotographed.
3. Materials/refinement: bands/cornice/foundation, palette below.
   Candidate was stage 3; independent judge HELD mean 3.30 (JUDGE.md).

## Palette / heights

Wall [0.52, 0.3, 0.22, 1], roof [0.45, 0.18, 0.12, 1], accent [0.18, 0.22, 0.26, 1], texture brick.
Wall material carries baseColorFactor (stage-3 write) so brick/wood does not
render pale. Eave 8.6 m, total 16.2 m (documented size /
photo proportion).

## Gaps

Stage-5 fix built, pending independent re-judge; dormer count/form and north elevation regularised from text (six dormers) + south photo.

## Independent judge (2026-12-31, did not sculpt)

Verdict **HELD**, mean 3.30 (massing/roof 3, openings/bays 3, features 2.5, materials/color 4, footprint fit 4); footprint_problem `none`. Full review in `JUDGE.md`. Long brick depot, steep red-tile hip, stone base/courses, arched ground + rectangular upper openings all read correctly. Largest discrepancy: dormers — nomination says roof 'broken by six dormers' and photo shows three large gabled south dormers with paired windows rising from near the eave; render shows one clear dormer and the rest as small peaks buried in the roof slope, so the signature rhythm is lost. Openings regular but upper sash small/irregular in render. Fix round: enlarge dormers to photo scale (wider, taller, front face at eave line, paired windows), keep six total.

## Stage-5 fix (held pending re-judge)

Enlarged all six dormers to photo scale (4.4 m wide, front face proud of the wall/eave line at v=±6.85, base below the eave so they break it, wall top 12.4 m, gable ridge 14.6 m) with paired regular windows (0.95 m, 9.3-11.9 m) on both fronts; upper sash regularised (1.35 m, 5.0-7.8 m). Hip slopes segmented along u (same surface) so the dormers read in the render instead of being painted over by one roof quad. Regular window sizes/heights kept throughout; wall material carries baseColorFactor (texture/wall colour from stage 3, write stage 5). Rebuilt `candidate.gltf` = `rounds/stage-5.gltf` (byte-identical, cmp-checked) and re-rendered `render.png`. Scores above are the stage-3 judge scores, unchanged; no new score claimed pending independent re-judge.
