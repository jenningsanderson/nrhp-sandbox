---
nrhp_ref: 80003939
name: Oljato Trading Post
state: utah
county: san_juan
city: Blanding
address: SW of Blanding
gers_id: ae67de52-b7e6-4bc0-b0b0-dbbd5b775536
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
lon: -110.31831622499999
lat: 37.03637655
eave_height_m: 3.0
total_height_m: 3.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003939.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003939.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003939
anchor:
  lon: -110.31831622499999
  lat: 37.03637655
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000354646625d945bc020d099b4a9844240c8f6104361945bc091e79f85a9844240517ef73361945bc040c7a244a6844240f46dc1525d945bc0cfaf9c73a6844240354646625d945bc020d099b4a9844240
  bbox:
  - -110.3184364
  - 37.0363241
  - -110.318196
  - 37.036429
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: 678a6a9d-569a-48e5-a473-70a70c1deafe
  judge_agent: 38805ed5-bc6d-47e9-9800-c95b60d1d4ee
  fix_agent: 8a80a4c9-6ec0-43cc-8ca9-2aa3eb281aa2
  rejudge_agent: cd4e495f-592a-492c-8e68-32c231fed3df
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80003939 — Oljato Trading Post

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Oljato Trading Post (1921, additions 1930s): roughly rectangular single-story adobe structure, flat/gently sloping roof (shingles on attached newer post, original log/branch dirt-sod roof), hogan in front included in nomination but not modelled (Section 7; Photos pp.1-4 viewed, stone/adobe front with small windows).

## Match decision

Top ae67de52 score 37.6, 2.4 m, 231 m2; margin only 4.1 over a2d95e44 (104 m2 north, likely addition/hogan-side block) — chosen by size/distance convergence with main post, identity held, anchor unverified.
Anchor = footprint ring vertex-mean (-110.31831622499999, 37.03637655), never the NRHP
point [-110.31817708399996, 37.03640070200004]. Footprint 231.1 m2, dist 2.4 m,
score 37.6, sources ['OpenStreetMap'], name None.
Duplicate-GERS check within tranche UT-7: chosen GERS used by this model only in tranche UT-7 (checked across all 27 building records; district/structure candidates not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches per Section 7 and photos.
3. Materials/refinement: stucco wall texture, trim bands,
   columns/chimneys/dormers as documented; lettering not modelled.

Heights: eave 3.0 m, total 3.5 m, from Section 7/photo proportion and
footprint scale. Gaps/inference are labelled in the sculpt.py docstring;
unseen elevations follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

stone/adobe texture (was stucco), regular small-window rhythm (6 front clear of door bay, 5 rear, 2/end), wide double entry door with flat canopy on posts and viga ends; flat roof kept flat. Hogan excluded (not modelled); main-post vs rival-block identity still unproven.

## Judge reviews

# Judge — 80003939 (UT-7, san_juan)

Independent judge (did not sculpt this model). Candidate rendered with
`pipeline/render_gltf_png.py` and compared against cache-ut7 nomination
Text/Photos evidence and the building README. Rubric: A massing/roof,
B openings/bays, C features, D materials/color, E footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/2/2/3/2.5 = 2.50
Verdict: HELD
footprintProblem: unsure-match

Largest discrepancy: Generic flat-roof block with sparse tiny openings; adobe/stone front and trading-post entry bay not readable, rival 104 m2 block unresolved.

Fix instructions: Verify main-post vs addition/hogan-side block, add documented front door/small-window rhythm and adobe texture; label hogan exclusion.

## Re-judge (stage 5)

Re-judge scores: 3/2.5/2.5/3.5/2.5 = 2.80
Verdict: HELD
Largest discrepancy: Identity unproven: rival 104 m2 block unresolved, cache does not prove chosen 231 m2 trace is main post vs addition; flat slab overwhelms small-window front.
footprintProblem: unsure-match
Regression check: Windows small/regular but sparse on long elevation; canopy posts grounded; flat roof correctly flat; silhouette generic slab, no overlaps.
Justification: Independent re-judge (did not sculpt/judge/fix); rendered candidate.gltf with pipeline/render_gltf_png.py, compared with cache-ut7 nomination photos/Section 7 via README evidence, and checked sculpt.py palette/texture (renderer may not show wall texture). Stone/adobe texture and double door/canopy added, but openings/features remain weak and identity-unproven, so HELD.
