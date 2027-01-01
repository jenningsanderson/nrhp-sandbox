---
nrhp_ref: '84003373'
name: Renfrow House
state: oklahoma
county: noble
city: Billings
address: Graves St. and Broadway
gers_id: 4ddce8a8-a1ab-4dd9-90f3-88407df98989
overture_version: 4
status: finished
held_reason: null
lon: -97.44551155
lat: 36.52765652
eave_height_m: 6.9
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003373.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003373.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003373
sculpt: sculpt.py
anchor:
  lon: -97.44551155
  lat: 36.52765652
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005e72929c825c58c0dcb930d28b434240d4caceec845c58c0be7273e08b434240dae6c6f4845c58c05b15979988434240b702af3b825c58c0255ef9878843424005e51137825c58c0bf78ab538a4342407cd058a0825c58c07eb72f568a4342405e72929c825c58c0dcb930d28b434240
  bbox:
  - -97.445615
  - 36.5276041
  - -97.4454477
  - 36.5277062
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 3.0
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

# 84003373 — Renfrow House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1900 Renfrow House two-story rock-faced ashlar approx 25x30 ft, convex mansard metal roof, two octagon-shaped bays (N-S and E-W), one-story NE porch on six columns/rusticated pedestals with mansard roof, one-story rear section, round-arch fanlight windows, three rock-faced chimneys, ornate dentil cornice, sandstone fence. Photos viewed.

## Match decision

Chosen GERS `4ddce8a8-a1ab-4dd9-90f3-88407df98989` v4, score 90.0, dist 0.0 m,
area 153.3 m², sources Microsoft ML Buildings. score90 point-in area153m2 14.9x11.1 fits house+porch/rear; margin over neighbour.
Anchor = footprint ring vertex-mean (-97.44551155, 36.52765652), never the NRHP point
(-97.44551949299995, 36.527616970000054).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.5×11 m block on footprint axes
   (u at 180°, front at +v, centre offset 0,0 m), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 6.9 m / total 8.6 m from nomination dimensions and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

## Judge reviews

# Judge — 84003373 Renfrow House
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-1 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 4/3/4/3/4 = 3.6
Verdict: PASS
Largest discrepancy: convex mansard metal roof reads as a plain hip and rock-faced ashlar/dentil cornice are flat pale; sandstone fence absent
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story house with octagon bay, columned porch with mansard roof, round-arch fanlight windows and three chimneys matches photos; footprint point-in score 90 fits house+porch/rear.
Regression/detail check: Windows regular, chimneys three correct, no spurious dormers/spire; porch columns present.
