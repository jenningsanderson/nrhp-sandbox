---
nrhp_ref: '86002983'
name: Building at 218 High Street
state: delaware
county: sussex
city: Seaford
address: 218 High St.
gers_id: 0d7dab7e-7cf7-4df6-b8fb-c9c49aa3b575
overture_version: 2
status: finished
lon: -75.61194095
lat: 38.641266599999994
eave_height_m: 6.2
total_height_m: 8.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002983.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002983.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002983
anchor:
  lon: -75.61194095
  lat: 38.641266599999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c1adbb792ae752c0dbe7e73c195243409c16bce82be752c01734e32318524340e5fc039b29e752c0861c5bcf105243400994032c28e752c04ad05fe811524340c1adbb792ae752c0dbe7e73c19524340
  bbox:
  - -75.612055
  - 38.641138
  - -75.6118269
  - 38.6413952
publishable: true
held_reason: null
footprint_problem: too-big
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 52295190-afce-4a8a-83b8-0cff298aad33
  judge_agent: 90ed14ce-d5d2-47a7-b9ee-fb05cd128dd4
  fix_agent: e593d711-3acc-4b4b-897d-28d3f84573d2
  rejudge_agent: 093491e1-f3a8-45a5-bf1b-c55741fe532b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86002983 — Building at 218 High Street

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

NPS Text p.1 + Photos pp.1,3 viewed. 'two-bay, two-story, front gable, frame house...converted to a store around 1910. The moulded cornice returns at the front gable end. A lunette is in the attic gable end. On the second story facade, there are two six-over-six...windows. A multi-paned showcase window and recessed doorway are on the first story...Six-over-six...windows are on the first and second stories of the west side. A screened porch with arched supports is to the west. To the rear is a transverse wing. The dwelling/store is covered with aluminum siding.' Photos: pale siding, dark shutters, storefront with door west + wide showcase east, screened porch west set back, brick neighbour east.

## Match decision

Top candidate chosen: score 35.4, dist 4.6 m, area 232.5 m2, 8.5x27.6 m rectangle whose south (front) end sits on the High St frontage at the NRHP point, immediately east of the 214 High St Cox store merged block (b96b9430, 809.5 m2, rejected as the Cox/merged block) and west of the brick neighbour footprint f3192b56 (148.9 m2, rejected: that is the brick building east in Photos) and Bon Appetit 172f5cea further east. Identity confident by frontage sequence 214-218-brick neighbour. Footprint is a plain rectangle: porch and transverse rear wing are inside it, split inferred.
Chosen GERS 0d7dab7e-7cf7-4df6-b8fb-c9c49aa3b575 v2, score 35.4, dist 4.6 m,
area 232.5 m2, Overture height 4.054322242736816, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None, evidence ['dist 4.6m'].
NRHP point [-75.61185058499996, 38.64111651300004] (never the anchor).
Anchor = footprint ring vertex-mean (-75.61194095, 38.641266599999994), unverified.
No Mapillary used; NPS photos sufficient.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands and
   documented features; lettering not modelled.

Heights: eave 6.2 m, total 8.7 m. Eave 6.2 m / ridge 8.7 m from two-story facade proportions in Photos pp.1,3; Overture height 4.05 m is below eave, not used.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring/comments. Status held pending
independent judge.

Stage 5 (fix, judge HELD 3.3): re-proportioned split vs Photos pp.1,3 — main
block shortened 18.8→16.0 m, transverse rear wing lowered (eave 4.2/ridge 6.2)
with clear roof step, screened porch shortened to front portion with two arches
(was three), west side three regular upper 6/6 with dark shutters + aligned
lower bays (was four), showcase split narrow+wide panes with post between,
invented east-side windows removed (blank party wall vs brick neighbour),
moulded cornice returns added at front gable. Long walls built in bays.
Render check: facade lunette/upper sash/showcase read, east wall blank, wing
step visible. Footprint rectangle split remains inferred; anchor unverified.

## Judge reviews

# Judge review — 86002983 Building at 218 High Street (independent judge, did not sculpt)
Final scores: 3.5/3.5/3.0/3.5/3.0 = 3.3
Verdict: HELD
Largest discrepancy: The plain 8.5x27.6 m rectangle is split into main block/screened porch/transverse rear wing by inference, so the long uniform main roof and porch/wing proportions are unverified against Photos pp.1,3.
footprintProblem: too-big
Justification: Massing/roof 3.5 — two-story front-gable main block, west screened porch and lower transverse rear wing are the right parts, but main block reads as one very long volume. Openings/bays 3.5 — front two 6/6 upper windows with dark shutters, attic lunette, recessed door + wide showcase correct; east-side rhythm invented, showcase shards in render. Features 3.0 — storefront cornice band and screened-porch arches present; moulded cornice returns reduced to a band. Materials/color 3.5 — pale aluminum/clapboard siding, dark shutters/roof matches photos. Footprint fit 3.0 — footprint is an undifferentiated rectangle containing porch and wing; split inferred, anchor unverified.
Identity: Confident — High St frontage sequence 214 Cox block / 218 / brick neighbour east matches photos; rejected neighbours are correctly identified.

## Re-judge stage-5 (separate judge, did not sculpt/fix)
Re-judge scores: 3.5/4.0/3.5/3.5/3.0 = 3.5
Verdict: PASS
Largest discrepancy: Split of the plain 8.5x27.6 m rectangle into main block/porch/transverse rear wing remains inferred, so rear proportions are unverified.
footprintProblem: too-big
Justification: Stage-5 fix verified in render/code vs Photos pp.1,3 — main block shortened 18.8→16.0 m, transverse rear wing lowered (eave 4.2/ridge 6.2) with roof step, screened porch shortened to two arches, west side three regular shuttered upper 6/6 with aligned lower bays, showcase split narrow+wide with post, invented east windows removed for blank party wall, moulded cornice returns added; openings 3.5→4.0, features 3.0→3.5. Regression check: front lunette, two shuttered upper 6/6, recessed door/showcase, storefront cornice and pale siding/dark roof/shutters retained, no new silhouette errors. Massing/materials 3.5, footprint fit 3.0 (all parts inside rectangle, split inferred, anchor unverified) — meets pass bar mean ≥3.5, none <3, footprint ≥3. Identity: confident by 214 Cox/218/brick-neighbour frontage sequence.
