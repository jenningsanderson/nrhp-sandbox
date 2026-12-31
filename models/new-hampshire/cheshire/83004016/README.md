---
nrhp_ref: 83004016
name: Cabot, T.H., Cottage
state: new-hampshire
county: cheshire
city: Dublin
address: Snow Hill Rd.
gers_id: d4c8ce97-d59d-425a-88b8-8547585015ce
overture_version: 4
status: finished
held_reason: null
lon: -72.06783616666667
lat: 42.898086166666666
eave_height_m: 6.2
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83004016.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83004016.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83004016
sculpt: sculpt.py
anchor:
  lon: -72.06783616666667
  lat: 42.898086166666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000051a39064560452c0548b8862f2724540cd902a8a570452c0ef91cd55f37245400af7cabc550452c0b1c398f4f772454027c286a7570452c09276a38ff972454002840f255a0452c03c2f151bf37245405089eb18570452c091f12895f072454051a39064560452c0548b8862f2724540
  bbox:
  - -72.068002
  - 42.897967
  - -72.067733
  - 42.898241
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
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

# 83004016 — Cabot, T.H., Cottage

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence (nomination text read; Photos PDF viewed)

1899-1900 Georgian Revival 2-story frame house, long rectangular plan, hipped roof with pronounced overhanging eaves, 3-columned pergola across front sheltering main doorway, 6/6 windows in double/triple groups against wide clapboard, shutters, small central chimney. Photo viewed: triple-window end wall, long front with pergola columns right.

## Match decision

Chosen GERS `d4c8ce97-d59d-425a-88b8-8547585015ce` v4, score 32.0, dist 8.0 m,
area 314.9 m². assumptive identity_held: nearest 8.0m, score 32.0, long ML outline (25.1m axis at 60deg) converges with long rectangular plan; second candidate 27m/370m2 rejected as neighbouring Pumpelly-complex building, farther from point.
Anchor = footprint ring vertex-mean (-72.06783616666667, 42.898086166666666), never the NRHP point
(-72.06803723499996, 42.89814567500008).

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 60°),
   roof forms per nomination/photo.
2. Openings/features: bay rhythm, doors and windows per nomination/photos.
3. Refinement: chimneys, porch/pergola/verandah, bands, steps as documented.

Eave 6.2m/total 9.2m from 2-story form + photo hip proportion; no Overture height. Unseen elevations follow the documented rhythm.
Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge 3.40): solid 20m pergola slab + end posts replaced by open 3-column pergola (front beam, wall plate, spaced rafters, terrace) only at door bay; shutters added; chimney/foundation de-accented. 25.1m plan length retained from footprint, still unverified. Saved `rounds/stage-5.gltf`.

## Judge reviews

# Judge review — 83004016 Cabot, T.H., Cottage
Judge agent: separate judge 7fc15b46-73a7-4bbb-91cb-98a226a1574b
Scores: M/O/F/Mat/FP = 3/4/3/4/3 = 3.40
Final scores: 3/4/3/4/3 = 3.40
Verdict: HELD
Largest discrepancy: Replace the solid 20m pergola slab with an open 3-column pergola at the documented front/door bay and verify the 25.1m plan length.
footprintProblem: complex
Inventory/photo: two-storey long rectangular Georgian Revival house, hipped roof with pronounced eaves, 3-column pergola across front sheltering door, 6/6 in double/triple groups, wide clapboard, shutters, small central chimney. Model captures hip, grouped windows, triple end wall and chimney. Pergola is a huge solid canopy on five posts, obscuring the facade and contradicting an open pergola; shutters are absent. White clapboard/dark roof is right. Nearest 8m long outline converges, but 25.1x11m/314.9m2 plan needs verification.
Regression/detail pass: window regularity and silhouette details (chimneys, dormers, tower/pergola/gambrel/Mansard as applicable) checked against NPS text/photos; identity scrutiny applied to assumptive matches flagged in README.

## Re-judge after stage 5
Re-judge scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Verify 25.1m plan length; add upper-storey shutters to match lower front groups.
footprintProblem: complex
Solid 20m pergola slab replaced by open 3-column pergola with beam, spaced rafters and terrace at door bay only, facade now readable; grouped 6/6 windows regular, hip roof/pronounced eaves and small chimney retained. No regression. Improvement from prior 3.40 and passes bar, with complex footprint/plan length still flagged.
