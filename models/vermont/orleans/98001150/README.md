---
nrhp_ref: '98001150'
name: Derby House Hotel
state: vermont
county: Orleans
city: Derby
address: Jct. of VT 105 (Main St.) and West St.
gers_id: 91b2f048-f26e-4801-9ae2-7f6d4892aadf
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Mansard and south-wall
  fixes land, but the front (east) porch wall is still only two windows + door below and two windows above
  (no centre upper door/window, no Queen Anne pane subdivision), the main block is 11.5x12 m vs documented
  45x40 ft (13.7x12.2 m), porch posts are five front / four side vs five unadorned posts on each side,
  and the enlarged rear ell has only single-floor regular windows with a single-window wall dormer vs
  the documented irregular 3x3-bay fenestration and paired wall-dormer surround.
lon: -72.13408461666667
lat: 44.947528049999995
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001150.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001150.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001150
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Mansard and south-wall
    fixes land, but the front (east) porch wall is still only two windows + door below and two windows
    above (no centre upper door/window, no Queen Anne pane subdivision), the main block is 11.5x12 m vs
    documented 45x40 ft (13.7x12.2 m), porch posts are five front / four side vs five unadorned posts
    on each side, and the enlarged rear ell has only single-floor regular windows with a single-window
    wall dormer vs the documented irregular 3x3-bay fenestration and paired wall-dormer surround.
  sculptor_agent: 7f3d4b06-b7b7-4027-b50c-65be89920b8a
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: 'reassigned: nearest unnamed 3c9bfdca is neighbour/fragment; chosen named footprint
  area257m2 matches 45x40ft main + 35x28ft ell'
sculpt: sculpt.py
anchor:
  lon: -72.13408461666667
  lat: 44.947528049999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008cedff2d920852c0c81869f349794640e3ca34f5950852c0f72004e44b794640187f36cd960852c0edc67196487946404e531564950852c070630edd47794640a27f828b950852c0e1f0dd4147794640de2dda2d930852c0c40b7d0b467946408cedff2d920852c0c81869f349794640
  bbox:
  - -72.1342042
  - 44.9474501
  - -72.1339221
  - 44.9476285
publishable: false
---

# 98001150 — Derby House Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate), `stage-5.gltf` (fix round after the independent
judge held stage 3 — see `JUDGE.md`). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and byte-identical
`candidate.gltf`/`rounds/stage-5.gltf` on 2026-12-30. Rendered to
`render.png` with `pipeline/render_gltf_png.py`. **Sculptor fix only —
awaiting independent re-judge; no score claimed.**

## Evidence (Section 7 read; nomination photos viewed)

- Wood-frame clapboard French Second Empire main block 45x40ft, 2.5-story 3x3-bay, dormered mansard (wood-shingle face, asphalt hipped top), stone foundation, facing east Main St.
- Two-story porch wraps east and south sides, five posts, flat roof, balustrade/valance; peaked lintels, 1/1 sash, Queen Anne panes first floor front/south, brick chimney front slope.
- Rear 1.5-story 3x3-bay gable ell 35x28ft, central south wall dormer with imbricated shingles. Photos front/south porch, rear ell.

## Match decision

Chosen 91b2f048 name-sim 1.00 dist36.4m; rejected 3c9bfdca (32.3, 7.7m, 190m2) and b8ccbc5d/a25ebdbf fragments as neighbours, noting 91b2f048 also appears as Jenne candidate and is claimed here only. Anchor = footprint ring vertex-mean (-72.13408461666667, 44.947528049999995), never the
NRHP point (-72.13400421699998, 44.947938340000064). Identity: reassigned-named (name-sim 1.00, 36.4m; area matches documented main+ell).
Footprint problem: reassigned: nearest unnamed 3c9bfdca is neighbour/fragment; chosen named footprint area257m2 matches 45x40ft main + 35x28ft ell.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/mansard top 10.2m from 2.5-story hotel photos; Overture height 4.4m rejected as under-read.
5. Stage-5 fix (independent judge held stage 3; largest discrepancy in `JUDGE.md`): plain hip replaced with a true mansard (steep wood-shingle face, cornice break band, hipped asphalt top), dormers reseated on the mansard face (three front, two per side), blank south porch wall given full 3-bay fenestration on both floors with peaked lintels (also on the front wall), and rear ell enlarged to documented 35x28 ft (10.7x8.5 m) with side/rear windows. Remaining gaps: Queen Anne pane subdivision, balustrade/valance detail and lattice skirt still simplified.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
