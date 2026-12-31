---
nrhp_ref: 02000169
name: Danner, J.W., House
state: oklahoma
county: beckham
city: Sayre
address: 408 N. Fourth St.
gers_id: c2fafa3e-0b2f-468e-ab66-7837a9cae6ee
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues
lon: -99.63971822
lat: 35.29510184
eave_height_m: 3.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000169.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000169.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000169
sculpt: sculpt.py
anchor:
  lon: -99.63971822
  lat: 35.29510184
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e9d495cff2e858c0cadfbda3c6a54140b44ea61bf2e858c02f1bf8acc6a54140b4379d09f2e858c05bc0bae0c2a5414044882b67efe858c007f07101c3a5414032625573efe858c030ab668cc5a5414008e00b38f0e858c0cb6f2c83c5a54140ea984e46f0e858c0826f3f85c8a54140b950f9d7f2e858c06aff5e65c8a54140e9d495cff2e858c0cadfbda3c6a54140
  bbox:
  - -99.639822
  - 35.2950097
  - -99.639612
  - 35.2951819
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000169 — Danner, J.W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting independent judge; footprint includes porch/yard extents, house modelled as documented near-square block. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

c.1905 one-and-half-story near-square rock-faced concrete block house, steep almost pyramidal hipped roof (ridge ~2ft perpendicular to facade) with four hipped dormers centred in each slope, boxed eaves, dormers clapboard with 1/1 window wide surround crown mould, full-width west front porch c.1910 virtually flat roof on large stucco corner piers + elliptical arches + battered posts flanking central steps (5 concrete steps), centred Craftsman multi-pane entry flanked by single windows, south three openings, east rear door+window, north two offset windows, concrete block foundation. Photos 1-3 viewed.

## Match decision

Chosen GERS `c2fafa3e-0b2f-468e-ab66-7837a9cae6ee` v4, score 90.0, dist 0.0 m,
area 253.7 m², sources Microsoft ML Buildings. score 90.0 point-in-footprint, area 253.7m2, margin 66.2; identity confident.
Anchor = footprint ring vertex-mean (-99.63971822, 35.29510184), never the NRHP point
(-99.63968821099996, 35.29507627700008).

## Model / stages / palette / heights

1. Massing: footprint-rooted block on footprint axes (u at 1.69°, u -9.18..9.36 m,
   v -10.03..8.7 m), roof/massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/signage as documented;
   lettering not modelled.

Heights eave 3.6 m / total 8.2 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient unless noted.

Stage 5 fix: arched full-width porch openings and stucco piers enlarged, porch roof emphasized. Regression check vs stage-3: additions only address the judge's largest discrepancy; no new massing beyond documented features; identity/footprint caveats unchanged where noted.

## Judge reviews

# Judge — 02000169 Danner, J.W., House
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-0 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: model spreads the near-square house over the full 18.5x18.7m porch/yard footprint, so the pyramidal hipped roof is oversized and the full-width arched front porch with stucco piers barely reads
footprintProblem: too-big
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Steep hipped roof and rock-faced block palette are right and dormers are coded, but in render dormers are small/lost in the oversized roof plane and the signature elliptical-arch porch, battered posts and central Craftsman entry do not read. Openings are sparse vs documented south three/north two. Identity confident (score 90) but footprint includes porch/yard extents, inflating massing.
Regression/detail check: Dormer windows regular, no spurious chimney/spire; porch arch silhouette is the missing detail, not over-complication.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3.5/3/2.5/3.5/2 = 2.90
Verdict: HELD
Largest discrepancy: model spreads the near-square house over the full 18.5x18.7m porch/yard footprint, so the pyramidal hipped roof is oversized and the full-width arched front porch with stucco piers barely reads
footprintProblem: too-big
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (arched full-width porch openings and stucco piers enlarged, porch roof emphasized). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
