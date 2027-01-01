---
nrhp_ref: '08001382'
name: Iowan's Hotel
state: iowa
county: Page
city: Essex
address: 508 E. Railroad St.
gers_id: d1c83303-fafb-4380-8459-6b55a7edf9fb
status: held
held_reason: "Independent re-judge below bar (mean 3.20): Paired sash densified the west front and frame addition now reads distinct from brick wing, but long side elevations remain comparatively sparse and the west centre gable/arched parapet/round blind window still do not read clearly in the render."
footprint_problem: none
lon: -95.30693050
lat: 40.83613950
eave_height_m: 10.8
total_height_m: 13.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08001382.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08001382.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08001382
quality:
  verdict: HELD
  mean: 3.20
  scores: {massing_roof: 3.5, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 3.0}
  footprint_fit: 3.0
  footprint_problem: none
  held_reason: "Independent re-judge below bar (mean 3.20): Paired sash densified the west front and frame addition now reads distinct from brick wing, but long side elevations remain comparatively sparse and the west centre gable/arched parapet/round blind window still do not read clearly in the render."
  review_status: "independent"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -95.30693050
  lat: 40.83613950
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture-iowa-w123 extract
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000070000005358a9a0a2d357c0594e42e90b6b4440ecdcb419a7d357c0aca8c1340c6b444057790261a7d357c03ab01c21036b4440d6027b4ca4d357c0874d64e6026b4440350bb43ba4d357c08cd651d5046b444006bb61dba2d357c01b6327bc046b44405358a9a0a2d357c0594e42e90b6b4440
  bbox: [-95.3071060, 40.8360252, -95.3068008, 40.8363113]
publishable: false
---

# 08001382 - Iowan's Hotel

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself). Rounds saved in `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf`
(+materials/refinement), `stage-5.gltf` (judge fix = candidate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`) and compared with the nomination
photos/description. No generic generator, no photo textures. Index/county
README are the coordinator's; not touched here. Status: **held, HELD (independent re-judge stage 5, mean 3.20)** (stage-5 fix applied). Nomination Text+Photos PDFs fetched cache-first from NPS
pdfhost (paced, sequential) into the shared Iowa nps-cache and read/viewed,
except where noted not digitized.

## Evidence

1906, 2-storey brick Colonial Revival hotel, basement half-storey above grade, rectangular main block with hipped asphalt roof, one-storey brick east wing and one-storey frame addition south of wing in the ell; cast-concrete water table and belt course; west facade five bays with slightly projecting centre gable rising above roofline, arched parapet flanked by brick columns, round blind window, double-door entrance with arched transom and arched stair window; 1/1 sash, some paired, large first-floor windows flanking entrance; south fireplace added 1950s replacing middle window. Photos: west front, north/south sides, rear with wing/addition/deck.

## Match decision

**Reassigned**: index match `d6cdc278` (72.9 m2 ML rectangle at NRHP point) rejected as one of a row of house-sized fragments west across Railroad St. Chosen `d1c83303` (ML, 659.7 m2, centroid ~54 m east of NRHP point): L-shaped outline east of Railroad St. at Burlington Ave. -- long west main block plus east wing with SE ell notch where the frame addition sits, matching nomination plan. **footprintProblem: none** (wing/addition are part of the listing); sculptor footprint-fit estimate 3.0/5. Anchor unverified.

## Stages

1. Massing on/against the Overture outline (see `sculpt.py` docstring).
2. Openings/features per evidence above.
3. Materials/refinement: bands/cornice/trim, palette wall [0.5, 0.28, 0.2, 1],
   roof [0.27, 0.26, 0.25, 1], accent [0.16, 0.19, 0.23, 1], texture brick. Eave
   10.8 m, total 13.3 m. Candidate was stage 3, HELD (independent judge mean 2.75/5).
4. Judge gate (stage 4, JUDGE.md): HELD below pass bar.
5. Stage-5 fix addressing the judge's largest discrepancy: window density corrected with regular rhythm: paired 1/1 sash in the four flanking west bays, north/south elevations densified to paired bays (south fireplace bay kept), exposed east main wall fenestrated and hidden in-wing windows removed; west centre bay projected deeper with stepped arched parapet, full-height flanking brick columns, enlarged double-door/arched transom/stair window and round blind window; frame addition distinguished from brick east wing by horizontal siding lines, wing given water-table/cornice bands, deck railed.
   Candidate = stage 5, HELD (independent re-judge stage 5, mean 3.20); no new scores
   claimed. Sculpt.py cleaned to a no-argument final-model script (no stage
   parameter); verified `rm candidate.gltf && uv run python sculpt.py`
   rewrites a candidate identical to `rounds/stage-5.gltf`, re-rendered
   to `render.png`.

## Gaps

- Main/wing/addition split inside merged ML outline estimated; no documented dimensions, heights from photo proportion; east elevation regularised.
