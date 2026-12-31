---
nrhp_ref: '11000337'
name: Garnett, Elmer and Lela, House
state: oklahoma
county: jackson
city: Altus
address: 801 E. Commerce St.
gers_id: 6482d253-07b1-471a-9160-7730da4cfb8c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held, text-only
lon: -99.324726
lat: 34.6413561
eave_height_m: 6.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000337.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000337.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000337
sculpt: sculpt.py
anchor:
  lon: -99.324726
  lat: 34.6413561
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000b2b15c80c7d458c047d224671752414040df71e5c7d458c0f4d3c96317524140645930f1c7d458c022bc87951b5241401c17c4f6c9d458c0168497851b5241401c00bbe4c9d458c09cf05c2915524140d514127ac7d458c06667d13b15524140b2b15c80c7d458c047d2246717524140
  bbox:
  - -99.3248269
  - 34.6412708
  - -99.3246751
  - 34.6414668
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held, text-only
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000337 — Garnett, Elmer and Lela, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless flagged text-only)

c.1927 two-story Mission Revival house approx 38x38ft excl front porch, east porte cochere, rear enclosed porch; flat foam roofs, stepped parapets with thick concrete caps, tile-end groups, arched openings, contributing two-story two-car brick garage rear. Section 7 read; Photos PDF not digitized (PNG placeholder) - text-only.

## Match decision

Chosen GERS `6482d253-07b1-471a-9160-7730da4cfb8c` v4, score 21.9, dist 18.1 m,
area 258.7 m², Overture height 4.635204315185547, sources ['Microsoft ML Buildings'].
REJECTED cand0 south across street; chosen cand1 north side score 21.9 dist 18.1m area 258.7, point longitude aligns, footprint includes rear garage - identity_held/complex. Anchor = footprint ring vertex-mean (-99.32472600, 34.64135610), never the NRHP point [-99.32480260699998, 34.64110687800007].

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.9×21.7 m block (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signs as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): porte-cochere canopy columns (was floating), taller stepped parapet tiers, tile-end row, arched side openings + entry transom. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 6.8 m / total 7.6 m from nomination/story count/photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos used, with text-only flags where Photos PDF was placeholder/not digitized.

## Judge reviews

# Judge — 11000337 Garnett, Elmer and Lela, House
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-5 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/3/2.5/3/2.5 = 2.80
Verdict: HELD
Largest discrepancy: text-only identity_held, footprint includes rear garage; stepped parapets, tile-end groups and arched openings weak, porte-cochere canopy reads floating.
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Two-story Mission block ~38ft square plus garage mass and flat roofs approximated. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: parapet caps present; no spurious dormers/chimneys, arched openings regular; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3/3/3/2.5 = 2.90
Verdict: HELD
Largest discrepancy: text-only identity_held/rear-garage footprint unchanged; porte-cochere now column-supported, parapets/tile-ends improved.
footprintProblem: complex
