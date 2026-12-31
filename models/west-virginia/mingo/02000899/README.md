---
nrhp_ref: 02000899
name: Elven C. Smith House
state: west-virginia
county: mingo
city: Williamson
address: 210 Little Oak St.
gers_id: 2e69bf91-32af-4209-bc5c-8dddcb4a6f18
overture_version: 2
status: finished
held_reason: null
lon: -82.2772419875
lat: 37.6769556625
eave_height_m: 6.9
total_height_m: 9.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000899.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000899.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000899
anchor:
  lon: -82.2772419875
  lat: 37.6769556625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000271829efbe9154c07592ad2ea7d6424045454195bf9154c075da649ea6d64240bc08ae4dbe9154c012f351eba2d64240ff733d76bc9154c03567d883a4d642405e031198bd9154c02d848bcba7d64240c8128c39be9154c0168a743fa7d64240d48f977fbe9154c033e59e09a8d64240d447e00fbf9154c09263a18ca7d64240271829efbe9154c07592ad2ea7d64240
  bbox:
  - -82.2773183
  - 37.6768469
  - -82.2771278
  - 37.6770031
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000899 — Elven C. Smith House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate, see JUDGE.md).
Status held: stage-5 fix candidate awaiting independent re-judge. Render in `render.png`.

## Evidence

1938 Neoclassical/Georgian Revival double-pile brick house (common-bond red brick, wood trim, asphalt shingle hip roof with dormers), main facade south with 3-bay classical symmetry, centered entrance with sidelights and segmental fanlight, large 26-pane picture windows flanking, paired 6/6 sash above with louvered shutters, full-height two-story center-bay portico with paired fluted columns, flat roof and Roman balustrade, gabled dormer above portico; west carport wing and east one-story porch wing with square columns and balustrade/balcony, exterior brick chimney on east elevation, 5-bay rear with shed dormer. Photos viewed: front portico over monumental stone retaining walls/stair (contributing structure, not modelled as building), east porch/garage below. Ceilings 8-10 ft.

## Match decision

Score 35.6, dist 4.4 m, area 160.1 m2, 14.3x11.3 m L/notched double-pile plan consistent with house; margin over next candidate (28.9). Accepted, anchor unverified (no point-in-footprint).
Anchor = footprint ring vertex-mean (-82.2772419875, 37.6769556625),
never the NRHP point [-82.27730013399997, 37.67702729400003]. Footprint 160.1 m2,
dist 4.4 m, score 35.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None, Overture height 4.96224308013916, version 2.
Identity confidence: medium-high: plan size/form and hillside setting fit; locator point offset NW, wings/portico project beyond footprint trace.
No Mapillary used.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.
5. Fix round (JUDGE.md): east porch deepened to a projecting one-story wing
   (3.0 m) on a closed raised brick base with step opening and four steps, ten
   square columns + two pilasters, balcony above with X-cross railing per
   Photo 11 — text/photo disagreement recorded: Section 7 says Roman
   balustrade identical to portico/carport, Photo 11 shows X-cross; west
   carport mirrored at same scale with square brick posts and X-cross
   balustrade; hip pitch lowered (total 9.15 m); rear dormer rebuilt as wide
   clapboard shed dormer, front/west dormers stay gabled; entrance rebuilt as
   paneled door + six-pane sidelights + segmental fanlight; shutters
   gray-brown against darkened glazing; rear regularized (5 even bays, small
   4/4 pair centered below raised brick panel with corbeled edge). Footprint/
   anchor unchanged, not moved to NRHP locator point.

Heights: eave 6.9 m, total 9.15 m. Eave 6.9 m / total 9.15 m (stage-5 lowered hip) from two stories with 8-10 ft ceilings + hip roof/photo proportion; Overture height 4.96 m not used as eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm.

## Judge reviews

Independent judge (did not sculpt): HELD 3/3/3/4/3 = 3.20, see JUDGE.md. Largest discrepancy was the compressed east porch/west carport. Stage-5 fix above addresses the judge fix instructions within the documented form; no re-judge yet, no new scores fabricated.
