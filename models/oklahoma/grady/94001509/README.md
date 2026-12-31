---
nrhp_ref: '94001509'
name: US Post Office and Federal Courthouse
state: oklahoma
county: grady
city: Chickasha
address: Jct. of Fourth and Choctaw Sts., SW corner
gers_id: fdc59a06-e801-498f-bbc1-4778f7c5e394
overture_version: 2
status: finished
held_reason: null
lon: -97.93715158
lat: 35.05208998
eave_height_m: 12.8
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001509.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001509.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001509
sculpt: sculpt.py
anchor:
  lon: -97.93715158
  lat: 35.05208998
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000bc26ffeef87b58c023a93b05af8641408bdb0d47fc7b58c04723fa10af8641400e750e54fc7b58c047d2c9ada48641403fc0fffbf87b58c0b817e2a2a4864140bc26ffeef87b58c023a93b05af864140
  bbox:
  - -97.9372759
  - 35.0518993
  - -97.9370687
  - 35.0522176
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

# 94001509 — US Post Office and Federal Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless flagged text-only)

Italian Renaissance Revival US Post Office/Courthouse: grey limestone, raised first floor over daylight basement plus 2nd/3rd/attic, monumental two-story columns flanked by Tuscan pilasters on front, arched windows, hipped red clay tile roof, bracketed cornice, wrought-iron balconets, entrance lanterns, large brick chimney north end. Photos viewed (east front colonnade).

## Match decision

Chosen GERS `fdc59a06-e801-498f-bbc1-4778f7c5e394` v2, score 36.2, dist 3.8 m,
area 651.7 m², Overture height 14.363309860229492, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
score 36.2 dist 3.8m area 651.7 name 'Chickasha City Hall' (current use of this building), margin 21; h14.36 corroborates; identity confident. Anchor = footprint ring vertex-mean (-97.93715158, 35.05208998), never the NRHP point [-97.93702809799998, 35.05207609100006].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.9×35.2 m block (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, towers/signs as documented; lettering not modelled.

Heights eave 12.8 m / total 16.2 m from nomination/story count/photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow documented rhythm.
Mapillary not used — NPS text/photos used, with text-only flags where Photos PDF was placeholder/not digitized.

## Judge reviews

# Judge — 94001509 US Post Office and Federal Courthouse
Independent judge (separate from sculptor, Oklahoma wave3 B). Evidence: cache-ok3-5 nomination Section 7 + Photos PDF first photo where digitized (text-only/substitute flagged in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match record. Renderer painter-order diagonals not penalised.
Scores: 3.5/3.5/3.5/3.5/4 = 3.60
Verdict: PASS
Largest discrepancy: monumental colonnade/balconets/lanterns thin vs east-front photo; attic level weak.
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Grey limestone, raised floor, arched windows, red tile hip, bracketed cornice and north chimney present; height corroborated. Scores reflect documented identity/footprint confidence as well as geometry; identity_held/merged/fragment matches cap footprint fit until rematch/verification.
Regression/detail check: chimney present; arched windows regular, no spurious dormers; window/opening regularity checked in render, no complexity without evidence noted beyond gaps above.
