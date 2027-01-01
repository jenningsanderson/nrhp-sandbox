---
nrhp_ref: '10000622'
name: Pond Creek Masonic Lodge
state: oklahoma
county: grant
city: Pond Creek
address: 126 Broadway Ave
gers_id: 46916914-4d82-47f5-bfe9-f53b49e0d7b5
overture_version: 4
status: finished
held_reason: null
lon: -97.79958049999999
lat: 36.671541500000004
eave_height_m: 6.9
total_height_m: 7.25
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000622.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000622.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000622
sculpt: sculpt.py
anchor:
  lon: -97.79958049999999
  lat: 36.671541500000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000247ec51a2e7358c0b936548cf355424055849b8c2a7358c0b936548cf355424055849b8c2a7358c06a317898f6554240247ec51a2e7358c06a317898f6554240247ec51a2e7358c0b936548cf3554240
  bbox:
  - -97.799689
  - 36.671495
  - -97.799472
  - 36.671588
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 10000622 — Pond Creek Masonic Lodge #125

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge-fix round).
Status held: judge HELD (see JUDGE.md); stage-5 fix candidate awaiting independent re-judge.

## Evidence (Section 7 read; photos viewed)

1953 Modern Movement split-level tan-brick lodge, flat roof dark-brown metal cornice, continuous glass-block band across south main facade wrapping east, 7 grade awning windows south separated by darker brown brick, entry portico half-story above grade with concrete slab roof/massive piers/planters, one-story stone-ashlar entry projection with shaped stone frame + Masonic emblem (emblem not modelled), west grade entry with cantilever hood + 4+4 awning windows, north 7 grade windows/no upper, aluminium glass doors. Photos in Text PDF viewed.

## Match decision

Chosen GERS `46916914-4d82-47f5-bfe9-f53b49e0d7b5` v4, score 38.6, dist 1.4 m,
area 199.2 m², sources Microsoft ML Buildings. score38.6 dist1.4 area199.2 19.4x10.3m, margin 38.2 over next; long E-W block matches south main facade/glass-block band.
Anchor = footprint ring vertex-mean (-97.79958049999999, 36.671541500000004), never the NRHP point (-97.79945684999996, 36.67151054200008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 19.4×10.3 m block on footprint axes (u at 0°), roof/portico/wing massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/portico/steps, awnings/signage forms as documented; lettering/emblems not modelled.

Heights eave 6.9 m / total 7.25 m from nomination form and photo proportion.
Palette WALL [0.72, 0.6, 0.44, 1], ROOF [0.28, 0.2, 0.16, 1], ACCENT [0.55, 0.68, 0.7, 1], texture brick.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos were sufficient for form; identity caveats above remain.

Stage 5 fix (judge HELD 3.4): glass-block band rebuilt truly continuous full south length wrapping SE corner onto east leg (segmented rects + corner joint + glass-block joints, panelled walls so it renders continuous); portico rebuilt with thicker concrete slab, massive east piers with three horizontal connectors, west pier, 6 half-story steps, planters flanking steps; darker stacked-bond brick separators between south grade windows; shaped stone frame around ashlar entry face (emblem not modelled). Awaiting independent re-judge.
Regression check vs stage-3: no added complexity without nomination/photo evidence; massing, footprint, anchor, heights unchanged.

## Judge reviews

# Judge — 10000622 Pond Creek Masonic Lodge #125 (independent, separate from sculptor)
Evidence: nomination Section 7 + photos in cache-ok1-3; candidate render viewed.
Scores: 3.5/3/3/3.5/4 = 3.4
Verdict: HELD
Largest discrepancy: continuous south glass-block band wrapping east does not read as a continuous band in the render, and the half-story entry portico slab/piers/steps are malformed relative to the documented concrete slab on massive piers with planters.
footprintProblem: none
Critique: Flat-roof tan-brick split-level block, dark metal cornice band, one-story ashlar entry projection, west cantilever hood, 7 grade awning windows south/north and west 4+4 rhythm are present in code and broadly in form; footprint match is strong (score 38.6, 1.4m, margin 38.2, 19.4x10.3m). Darker stacked-bond brick separators, shaped stone frame/emblem, aluminium doors and split-level grade change are simplified/absent. Regression/detail: grade windows regular, no invented chimneys/dormers/signage; glass-band continuity and portico silhouette are the fix targets.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: glass-block band now continuous but segmented/triangular in render; shaped stone emblem and split-level grade change still simplified/absent
footprintProblem: none
Re-judge (separate): stage-5 render vs cached NPS photos/Section 7 (cache-ok1-3). Continuous south band wrapping east, portico slab/piers/steps/planters and brick separators rebuilt; footprint match strong. Regression vs stage-3: grade windows regular, no invented chimneys/dormers/signage.
