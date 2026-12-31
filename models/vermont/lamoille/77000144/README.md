---
nrhp_ref: '77000144'
name: Nye Block
state: vermont
county: Lamoille
city: Johnson
address: Main and Railroad Sts.
gers_id: 0dcc9429-93f6-4b85-8d31-213ae5a1bcb2
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Truncated footprint
  remains decisive: model is ~22 m deep vs the documented 126 ft (38.4 m) Railroad St facade, so the rear
  third, long SE elevation rhythm and recessed SE porches are missing/compressed even though the mansard
  itself is now correct in form.'
footprint_problem: "partial/truncated footprint: Overture wedge is ~22m deep vs documented 126ft (38.4m)\
  \ Railroad St facade; front 40ft facade and angled sides match, rear portion missing from footprint\
  \ \u2014 modelled to footprint plan, identity confident"
lon: -72.6811969
lat: 44.635592700000004
eave_height_m: 6.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000144.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000144.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000144
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.0
  sculptor_agent: d8f7649a-4013-4588-ab68-ec61acbb9cee
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 2.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Truncated footprint
    remains decisive: model is ~22 m deep vs the documented 126 ft (38.4 m) Railroad St facade, so the
    rear third, long SE elevation rhythm and recessed SE porches are missing/compressed even though the
    mansard itself is now correct in form.'
sculpt: sculpt.py
anchor:
  lon: -72.6811969
  lat: 44.635592700000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000bdfc4e93992b52c03b90508e5d514640b63643609b2b52c0441db171585146404de8e4fb982b52c0f1f67bbd56514640e83c19d2972b52c025d0bb0c5a514640478a6df7972b52c002840f255a514640dc07c5fb962b52c0001c7bf65c514640a633e664982b52c0005efaf25d5146407c2766bd982b52c095db51f75c514640bdfc4e93992b52c03b90508e5d514640
  bbox:
  - -72.6813584
  - 44.6354596
  - -72.6810903
  - 44.6356796
publishable: false
---

# 77000144 — Nye Block

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge).
Stage-5 = candidate, verified identical to `rounds/stage-5.gltf` after a
no-arg `uv run python sculpt.py` run on 2026-12-30. Rendered with
`pipeline/render_gltf_png.py` (`stage-5-render.png`) and regression-checked
against stage 3. **Stage-3 judge scores below; no stage-5 score claimed —
awaiting independent re-judge.**

## Evidence (nomination Text Section 7 read; Photos viewed; cache-lamoille)

- 1868-69, 2-story clapboard, full mansard, ochre/brown polychrome, granite/rock foundation (Sec.7)
- 40ft NE main facade, 126ft SE Railroad St facade, ~20ft rear, angled SE (~25deg) and NW (~10deg) sides — wedge plan
- Four-bay 2-story porch across NE front, chamfered posts, sawn brackets, turned balustrade; imbricated polychrome slate mansard, slate hipped cap, 3 panelled stove chimneys
- Recessed storefront: two plate-glass windows flanking recessed door+transom; 2/2 sash elsewhere, bracketed sills/entablatures; mansard windows in axis with bays below (photos 1-2 viewed)

## Match decision

Chosen 0dcc9429 score38.6 dist1.4m commercial wedge at Main/Railroad; db39c4bf (20.7m, 2020m2) and ee645f06 (20.8m) rejected as neighbours/oversize. Footprint depth short vs Sec.7 — see footprintProblem. Anchor = footprint ring vertex-mean (-72.6811969, 44.635592700000004), never the
NRHP point (-72.68130980099994, 44.635480346000065). Footprint problem: partial/truncated footprint: Overture wedge is ~22m deep vs documented 126ft (38.4m) Railroad St facade; front 40ft facade and angled sides match, rear portion missing from footprint — modelled to footprint plan, identity confident.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 6.4m (2 stories), mansard/cap superseded by stage 5 (sloped mansard 6.4-9.0m, hipped cap 10.2m, chimneys 11.0m); Overture height 5.76m is eave-ish under-read.
Gaps/inference: Rear third missing from footprint (not invented beyond footprint); bracket/balustrade detail simplified to posts/rails/bands.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.80/5** (massing_roof 2.5,
openings_bays 3.0, features 3.0, materials_color 3.5, footprint_fit 2.0).
Largest discrepancy: the signature mansard was two stepped vertical prism
tiers with a flat cap instead of the steep continuous polychrome slate
slope with windows set in it; compounded by the truncated footprint
(~22 m deep vs documented 126 ft Railroad St facade).

Stage-5 changes: mansard rebuilt as a true sloped frustum from the wall
plate (6.4 m) to an inset polygon at 9.0 m, in three polychrome slate
bands (roof/accent/roof, for the documented imbricated polychrome slate),
with a slate hipped cap above (to 10.2 m). Dormer windows are now quads
lying in the slope plane with trim surrounds, in axis with bays below, at
the documented counts (SE 5+4, NW 6, front 2 -- one per front footprint
edge -- rear 2). The stray stage-1 cap box was removed; chimneys reseated
on the cap. The truncated footprint is unchanged (rear third still not
invented beyond the footprint; footprintProblem stands).

Regression/detail pass vs stage 3: wedge plan, storefront, side rhythms,
two-story porch + SE return, foundation, brackets/rail and palette
unchanged and regular; dormer panes are regular rectangles in the slope,
no overlapping/irregular openings. Rendered (`stage-5-render.png`) and
compared with stage 3/photo 1 description: continuous steep slope,
dormers in the slope, polychrome band. `candidate.gltf` verified
identical to `rounds/stage-5.gltf`. **Verdict pending independent
re-judge; status unchanged (held), no new score claimed.**
