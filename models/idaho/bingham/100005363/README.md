---
nrhp_ref: '100005363'
name: Just, Nels and Emma, House
state: idaho
county: bingham
city: Firth
address: 995 Reid Rd.
gers_id: f30f5f10-9951-4885-918a-d5c8d45baffb
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.102989
lat: 43.2624075
eave_height_m: 3.4
total_height_m: 6.85
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005363.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005363.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005363
sculpt: sculpt.py
anchor:
  lon: -112.102989
  lat: 43.2624075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000a1d80a9a96065cc04d309c6b98a14540e2934e2498065cc04d309c6b98a14540e2934e2498065cc05589b2b794a14540a1d80a9a96065cc05589b2b794a14540a1d80a9a96065cc04d309c6b98a14540
  bbox:
  - -112.103036
  - 43.262351
  - -112.102942
  - 43.262464
footprint_problem: none
publishable: false
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005363 — Just, Nels and Emma, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1887 Just house (Idaho SHPO nomination PDF; NPS pdfhost returned placeholder PNG): 1.5-story side-gabled brick home facing east, basalt rubble foundation, asymmetrical rectilinear plan, rear offset north ~8ft with shallower shed roof/asymmetrical north gable, full-width shallow front porch on four chamfered posts, front door slightly right of centre with transom, two-over-two sash either side, single gabled dormer right of centre (1930), brick chimneys at both gable ends, stucco parging band below sills. SHPO photos are portraits/figures at end; exterior from Section 7 text.

## Match decision

Top candidate score 42.3, polygon-overlap 1.00, area 95.2m2, 12.5x7.6m; dist 27.7m to NRHP point but inside nomination polygon. Rejected larger farmstead buildings 54-115m away (contemporary farmstead).
Match confidence: medium-high (polygon overlap; rural farmstead). Chosen GERS f30f5f10-9951-4885-918a-d5c8d45baffb v4, score 42.3, dist 27.7m, area 95.2m2, evidence ['polygon-overlap 1.00 of footprint'].
Anchor = footprint ring vertex-mean (-112.102989000, 43.262407500), never the NRHP point [-112.10298478164542, 43.26271419976252].

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.5x7.6 m model on footprint axes (u at 90.0°, centre offset 0.0,-0.0 m from anchor; front facade -v), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; unseen faces kept plain/sparse, no invented regular grids.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 3.4 m / total 6.3 m from nomination form, documented dimensions and photo proportion.
Wall [0.58, 0.34, 0.26, 1], roof [0.42, 0.38, 0.34, 1], accent [0.85, 0.78, 0.64, 1], texture brick.
Gaps: interior/rear details from text only where photos do not show them. Mapillary not used — NPS/SHPO text+photos were sufficient.

## Stage 5 fix (independent-judge HELD)

Plain dark-glazing sash/picture/arch/disc openings via local helpers (no X/star muntins; outward from model centre, not merged centroid), wall baseColorFactor so brick/stone/log colour reads without texture. brick walls/basalt foundation, two-over-two sash, full-width porch seated on deck with square posts, dormer and gable-end chimneys seated through ridge. Stage-4 is the judge-gate copy of stage-3; stage-5 = candidate, verified no-arg run.

## Stage 6 fix (stage-5 rejudge HELD)

Front door/transom and two-over-two sash enlarged with light surround so they read under a shallower, raised porch roof; side/rear sash rhythm completed; dormer widened; porch posts seated on deck. Plain sash/openings only (no X/star muntins), documented materials, floating elements seated, merged/complex models kept inset at documented scale, facade orientation as documented; FOOTPRINTS/anchor unchanged. Stage-6 = candidate, verified no-arg run; `rounds/stage-6.gltf` is the candidate copy.

## Judge reviews

# Judge review — 100005363 Just, Nels and Emma, House

Independent judge, stage-3 model (`rounds/stage-3.gltf`) rendered in 4 rotations and compared with nomination Section 7 and cached photos. Scores are massing/openings/features/materials/footprint-fit, each /5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3.

Scores: 3/2/2/2/4 = 2.6
Verdict: HELD
Largest discrepancy: Detached floating chimney and broken/floating front porch; beige walls instead of brick with basalt foundation, X windows instead of two-over-two sash
footprintProblem: none

Side-gable 1.5-story massing and footprint scale are plausible, but render shows a chimney floating clear of the roof in multiple rotations, porch posts/roof fragmentary, dormer and gable-end chimneys not cleanly seated. No exterior photo in cache (portraits only), judged against Section 7 text.

Final scores: 3/2/3/4/4 = 3.2
Verdict: HELD
Largest discrepancy: Brick/basalt colour, seated porch/dormer/gable chimneys fix stage-3 floating/beige failures, but front door and two-over-two sash under porch barely legible, side openings sparse
footprintProblem: none

Final scores: 3/3/3/4/4 = 3.4
Verdict: HELD
Largest discrepancy: Front door/sash enlarged under raised porch and side rhythm fuller vs stage-5, but overscaled steep roof dominates, dormer barely legible and gable/side sash sparse (exterior judged from Section 7; cache photos portraits/cabin)
footprintProblem: none
