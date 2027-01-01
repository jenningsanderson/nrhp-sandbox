---
nrhp_ref: '100002503'
name: Williams Township School
state: minnesota
county: koochiching
city: Clementson
address: 740 Cty Rd 89
gers_id: 340967b0-3c3d-4f95-a65c-8844f99cec10
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -94.4075291
lat: 48.70215733
eave_height_m: 3.35
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002503.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002503.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002503
sculpt: sculpt.py
anchor:
  lon: -94.4075291
  lat: 48.70215733
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d2657b3e149a57c0bc314e8de1594840e3e13d07169a57c0fe3a81fae0594840b9ef62ab159a57c0a6b33808df594840a873a0e2139a57c0cfea2e9adf594840d2657b3e149a57c0bc314e8de1594840
  bbox:
  - -94.4075945
  - 48.7021189
  - -94.4074637
  - 48.7021958
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002503 — Williams Township School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1909 one-room school: one-storey gable-roofed white drop-siding rectangle 21ft front (west) x 33ft sides, eave 11ft, peak 19ft, centre front door flanked by 1/1 windows, S facade two 1/1 windows, N facade four grouped 1/1 windows off-centre east, rear blank, reddish-brown metal roof c.2000, brick chimney NE corner rising ~6ft above roof with tall flue. Photos PDF placeholder; text read, labelled text-only.

## Match decision

chosen candidate idx1 score 25.3 dist 14.7m area 56.1m2 margin_vs_other -5.0 sources Microsoft ML Buildings name=None; footprint 8.3x6.8m at 13.5deg. Anchor = footprint ring vertex-mean (-94.40752910, 48.70215733), never the NRHP point [-94.40778423299997, 48.70222035100005].
Identity: identity_held: nearest candidate rejected by size (137m2/17.3m long vs documented 64m2 6.4x10.1m); chosen 2nd candidate 56m2 at 14.7m, assumptive, awaiting judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted 8.3×6.8 m on footprint axes (u at 13.5°, centre offset -0.0,0.0), roof/massing per nomination.
2. Openings/features: bay rhythm, doors/windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/dormers/sign boards as documented; lettering not modelled.

Heights eave 3.35 m / total 5.8 m from nomination form and photo proportion.
Palette wall [0.93, 0.92, 0.88, 1] roof [0.45, 0.25, 0.18, 1] accent [0.3, 0.3, 0.32, 1] texture clapboard.
Gaps/inference flagged in held_reason; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos (or text where Photos PDF placeholder) were used; see Evidence.

## Judge reviews

# Judge - 100002503 (mn17j, independent judge, not sculptor)

Scores: 3.5/4/3.5/4/2.5 = 3.50
Verdict: HELD
Largest discrepancy: identity is assumptive: chosen 56.1m2 candidate at 14.7m (score 25.3, margin -5.0) after rejecting the nearer 137m2 candidate; model is 8.3m long vs documented 33ft/10.1m
footprintProblem: unsure-match
leaveOffMap: identity not established - assumptive 2nd candidate, verify footprint on imagery/ground before publishing

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Text-only evidence (Photos PDF placeholder). As a building it is faithful: white drop siding, reddish-brown metal gable roof, centre west door flanked by windows, two south windows, four grouped north windows off-centre east, blank rear, tall NE brick chimney with flue (model 8.2m, slightly over the ~7.6m implied by 19ft peak + 6ft). Front width 6.8m matches 21ft, but length is ~1.8m short. The hold is the match, not the sculpt: nearest candidate was rejected on size and this one is unconfirmed.

## Regression / detail check
Stage-1/2/3 glTFs all present and distinct; candidate.gltf is byte-identical to stage-3. No stage-3 complexity without evidence was found beyond the items named above; window regularity/bay rhythm, chimneys, dormers, signage and silhouette details were checked against Section 7/photos (statue-vs-spire type errors: none; spire/dome simplifications noted where present). Rendered with pipeline/render_gltf_png.py - note that renderer ignores wall textures (tan walls in render are an artifact; materials scored from sculpt.py WALL/TEXTURE) and its painter sorting can bury overlapping geometry, so openings were also verified from sculpt.py coordinates.

Evidence: nomination Text + Photos from cache-mn17 (placeholder Photos PDFs for 100002502/100002503 labelled text-only). No sculpt.py edits made by judge.
