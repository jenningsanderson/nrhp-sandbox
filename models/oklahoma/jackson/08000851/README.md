---
nrhp_ref: 08000851
name: Wichita Falls & Northwestern Railroad Passenger Depot
state: oklahoma
county: jackson
city: Altus
address: 523 S. Main St.
gers_id: c63e185a-6214-4f73-9a50-dfcd86003d54
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held (rejected merged nearest)
lon: -99.3342678
lat: 34.63230584
eave_height_m: 4.4
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000851.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000851.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000851
sculpt: sculpt.py
anchor:
  lon: -99.3342678
  lat: 34.63230584
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d972d30b63d558c02ca281b3ef504140806f891263d558c013b06719f35041407d8bf3dc67d558c00d7d66fff25041403cb36ecd67d558c06499d942eb504140d96f37d263d558c0ed4ed257eb504140a9eb9ada63d558c0af2479aeef504140d972d30b63d558c02ca281b3ef504140
  bbox:
  - -99.3344643
  - 34.6321796
  - -99.3341703
  - 34.6324188
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held (rejected merged nearest)
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000851 — Wichita Falls & Northwestern Railroad Passenger Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless flagged text-only)

1909-10 one-story brick Prairie School depot, concrete foundation, moderate hipped asbestos-shingle roof (orig ceramic tile) with south cross gable, east outdoor platform under dropped hipped roof, wide boxed eaves with triangular knee supports, brick slope chimneys SW, false half-timbering in south bay gable, flat-arched window headers, round-arched door headers, boarded openings. Photos viewed.

## Match decision

Chosen GERS `c63e185a-6214-4f73-9a50-dfcd86003d54` v4, score 16.3, dist 23.7 m,
area 633.0 m², Overture height 4.757052898406982, sources ['Microsoft ML Buildings'].
REJECTED cand0 2321.9m2 merged polygon 15.1m; chosen cand1 score 16.3 dist 23.7m area 633 L-plan - identity_held, footprint includes platform. Anchor = footprint ring vertex-mean (-99.33426780, 34.63230584), never the NRHP point [-99.33453411799997, 34.63262183200004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 26.9×26.4 m block (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signs as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): half-timber studs/rails on south gable, boarded front openings, platform roof columns + knee braces, sign band. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 4.4 m / total 6.6 m from nomination/story count/photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos used, with text-only flags where Photos PDF was placeholder/not digitized.

## Judge reviews

# Judge — 08000851 Wichita Falls & Northwestern Railroad Passenger Depot
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-5 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3.5/3/3/3.5/2.5 = 3.10
Verdict: HELD
Largest discrepancy: identity_held rejected merged nearest; footprint includes platform, boarded openings and half-timbered south gable sparse.
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Hipped roof, south cross gable, dropped platform roof, knee supports and slope chimneys present. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: chimneys present; arched/flat headers regular where coded; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: identity_held/platform footprint unchanged; half-timbered gable/boarded openings/platform columns now read.
footprintProblem: complex
