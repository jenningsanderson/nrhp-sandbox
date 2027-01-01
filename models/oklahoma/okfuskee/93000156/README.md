---
nrhp_ref: '93000156'
name: Weleetka Town Hall and Jail
state: oklahoma
county: okfuskee
city: Weleetka
address: Jct. of OK 75 and Seminole
gers_id: b865a6a4-1a39-4b65-9b2f-ea6078a1156c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.13651416
lat: 35.33591736
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000156.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000156.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000156
sculpt: sculpt.py
anchor:
  lon: -96.13651416
  lat: 35.33591736
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000081c2ead9bd0858c081f7448df8aa4140b80f2f3ebb0858c08d2f359df8aa414029835957bb0858c0ab7f6b8203ab4140113eef21bc0858c02e02637d03ab4140f9fb2026bc0858c0fdd3b25a05ab4140a553b2f7bd0858c0da59f44e05ab414081c2ead9bd0858c081f7448df8aa4140
  bbox:
  - -96.1365947
  - 35.3357102
  - -96.1364284
  - 35.3361009
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 93000156 — Weleetka Town Hall and Jail

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Section 7 + 3 photos viewed: 1910 Romanesque Revival coursed quarry-faced sandstone, originally 80x40ft two-story with 3-story corner tower; 1940 redesign removed 2nd floor + tower upper stories, now one-story gabled (asphalt) with offset one-story gabled entry portal, arched entries with stone voussoirs retained, 8/2 sashes some remaining west, north-end addition. Model is present (1940) form per photos.

## Match decision

Chosen GERS `b865a6a4-1a39-4b65-9b2f-ea6078a1156c` v4, score 90.0, dist 0.0 m,
area 594.9 m², sources Microsoft ML Buildings. score 90 point-in-footprint, margin 89.9; footprint 14.5m wide x 43m long incl. north addition (narrower west part) - longer than original 80ft, addition included.
Anchor = footprint ring vertex-mean (-96.13651416, 35.33591736), never the NRHP point
(-96.13644683399997, 35.33581477300004).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u -7.3..7.8 m, v -22.9..20.3 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

5. Fix round (stage-5, addressing judge's largest discrepancy): floating sign fragment removed, paired 8/2 west sashes, voussoir blocks over portal arch, trim break + coping distinguishing north addition, gable vent. Regression check vs stage-3: additions are documented features only, window regularity preserved, no new massing invented.

Heights eave 4.6 m / total 7.6 m from nomination form and photo
proportion. Palette WALL [0.58, 0.42, 0.32, 1] / ROOF [0.42, 0.4, 0.38, 1] / ACCENT [0.2, 0.2, 0.2, 1],
texture stone. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 93000156 Weleetka Town Hall and Jail
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok2-2 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3/2.5/3/3.5/3 = 3.00
Verdict: HELD
Largest discrepancy: footprint includes north addition making model over-long vs original 80ft; arched entries/8/2 sashes sparse and a floating window fragment shows in render.
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Present 1940 one-story gabled stone form, offset entry portal and voussoir arches correctly modelled not 1910 tower form. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: no invented tower; arched openings regular, fragment to remove; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.

## Re-judge (stage 5, separate judge)
Independent re-judge of stage-5 candidate (= rounds/stage-5.gltf, verified) against nomination evidence in README/cache and prior judge discrepancy; render checked where available (painter-sort occlusion discounted), regression/detail check vs stage 3: openings regular/on wall planes, no complexity without evidence, silhouette details as documented.
Final scores: 3/3/3/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: north-addition footprint over-long unchanged; floating fragment removed, arched entries/sashes improved.
footprintProblem: complex
