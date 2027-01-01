---
nrhp_ref: '94001100'
name: White, Arvine and Elizabeth W., House
state: iowa
county: Monroe
city: Albia
address: 309 N. Main St.
gers_id: 8c866a89-4737-4947-a942-f130524f8b93
status: held
verdict: held
held_reason: "independent re-judge stage-5 below bar (mean 3.42); mean just below 3.5; bay/cornice and wing material split still tokenised"
lon: -92.807616
lat: 41.0305905
eave_height_m: 6.8
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001100.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001100.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001100
quality:
  verdict: held
  score: 3.42
  mean: 3.42
  scores: {massing_roof: 3.7, openings_bays: 3.5, features: 3.4, materials_color: 3.3, footprint_fit: 3.2}
  footprint_fit: 3.2
  footprint_problem: none
  held_reason: "independent re-judge stage-5 below bar (mean 3.42); mean just below 3.5; bay/cornice and wing material split still tokenised"
  review_status: "independent re-judge stage-5 (not sculptor), 2026-12-31"
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -92.807616
  lat: 41.0305905
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 010300000001000000050000008177f2e9b13357c0249c16bce88344407765170cae3357c0249c16bce88344407765170cae3357c05875560bec8344408177f2e9b13357c05875560bec8344408177f2e9b13357c0249c16bce8834440
publishable: false
---

# 94001100 - White, Arvine and Elizabeth W., House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; final clean script builds stage 5 exactly). Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix round, candidate; stage 4 was the judge gate, no model). Rendered `render.png` with `pipeline/render_gltf_png.py`, compared with nomination photos. No generic generator, no photo textures, no Mapillary used. Index/county README not touched. Status **held**, verdict **held**, held pending independent re-judge after the stage-5 fix; scores above are the stage-3 independent judge's, unchanged until re-judged.

## Evidence

c.1855-61, two-story brick block 32 ft 6 in facade x 30 ft sides, facade east four symmetrically arranged bays with front door at south end, low-pitched hipped roof with deck asphalt, stone water table/foundation irregular ashlar, common-bond brick (painted white in photos), stone sills/lintels, brick cornice approx eight protruding courses painted white no brackets, south 1-story bay window with S-curve bracket cornice + small round stairwell window (c.1950 install), later exterior wall chimney north, rear 1.5-story wing 20x32 ft in three sections (central brick on stone foundation, flanking frame clapboard on stone footings) under one moderate gable-end roof, wooden cornices/cornice returns. Photos: east/south and east/north, peeling white paint, rear wing west.

## Match decision / footprintProblem

footprintProblem: **none**. Matched GERS `8c866a89-4737-4947-a942-f130524f8b93` v4 retained (see Gaps). FOOTPRINTS in sculpt.py carries gersId/version/outline; anchor is footprint ring vertex-mean, never NRHP point.

## Stages

1. Massing: footprint-locked volumes and roof forms as evidenced.
2. Openings/features: regular doors/windows at nomination bay counts.
3. Materials/refinement: bands/cornice/water table, texture and wall colour.
4. Judge gate: independent judge below bar (see JUDGE.md); no geometry change.
5. Stage-5 fix (judge largest discrepancy: rear-wing material split + bay/cornice detail): rear wing sections differentiated — flanking frame sections get clapboard siding strips and stone footings, central brick section a stone foundation, section joints at the true boundaries; south bay given a stepped S-curve bracket cornice with brackets; eight-course brick cornice rebuilt as four stepped protruding courses; stone lintels/sills on the east facade, chimney cap/shoulder and wing cornice returns added. Footprint fit unchanged (none). Candidate = stage 5.

## Palette / heights

Eave 6.8 m, total 8.8 m (nomination dimensions where given, else photo proportion).

## Gaps

- ML rectangle 19.8x11.2 m encompasses main block + rear wing; wing section boundaries/clapboard-vs-brick split approximated. Original sash configuration unknown (1/1 replacements); regular sash modelled. Bay-window plan and round-window size from photos/text only.
- Independent re-judge of the stage-5 candidate still owed; scores above are the stage-3 independent judge's and do not yet reflect the fix round.

## Re-Judge — stage 5 (independent, 2026-12-31)

Independent re-judge agent (not the sculptor; session 9b845ff4-22ff-4c80-bb98-956ed90c320a), Iowa W3-10. Evidence: `render.png` stage-5 render (candidate.gltf verified byte-identical to `rounds/stage-5.gltf` by sha256) vs NPS nomination text/photos from cache only (no new NPS fetch, no Overpass), README/JUDGE.md stage-3 scores and stage-5 fix description. No sculpt edits made by judge.

Scores (massing_roof / openings_bays / features / materials_color / footprint_fit): 3.7 / 3.5 / 3.4 / 3.3 / 3.2 — mean 3.42. Pass bar mean ≥3.5, none <3, footprint_fit ≥3: **FAIL — held, ships with quality noted, publishable false**. footprint_problem: none.

Stage-5 fix verified: rear-wing flanking clapboard strips + stone footings vs central brick section on stone foundation with true section joints, south bay stepped S-curve bracket cornice, four stepped protruding cornice courses, east stone lintels/sills, chimney cap/shoulder, wing cornice returns. Regression/detail: four-bay east facade with door at south end, low hipped roof/deck, small round south window and tall north chimney match text/photos, bays regular, no regression. Deductions: S-curve bay and eight-course cornice still small/tokenised in render, central-vs-flanking wing material contrast weak (all pale), sash generic 1/1. Footprint 19.8x11.2 m encompasses main+wing, fit 3.2/none. Largest discrepancy: bay/cornice legibility and wing material contrast. Next targeted fix could clear bar.
