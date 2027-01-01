---
nrhp_ref: '80002076'
name: West Riverside School
state: minnesota
county: isanti
city: Cambridge
address: Co. Hwy. 14
gers_id: 2fa44fb7-1d2a-445a-a03d-94e8cb695e28
overture_version: 4
status: finished
held_reason: null
lon: -93.245581
lat: 45.58346365
eave_height_m: 4.3
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002076.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002076.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002076
sculpt: sculpt.py
anchor:
  lon: -93.245581
  lat: 45.58346365
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002018f66ab64f57c0e75c401eb0ca46409c8c2ac3b84f57c04d987a27b0ca46404eaac7c7b84f57c0b9ca6ec1adca4640d235936fb64f57c0548f34b8adca46402018f66ab64f57c0e75c401eb0ca4640
  bbox:
  - -93.2456531
  - 45.5834265
  - -93.2455089
  - 45.5835008
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.9
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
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

# 80002076 — West Riverside School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless labelled text-only)

One-story buff-brick school approx 25x37ft, three by four bays, faces east, central projecting pavilion with panelled door/transom flanked by tall narrow arched windows, open bell tower with black iron bell, slightly concave pyramidal roof on four turned posts with flagpole, decorative brick course above windows/door, four windows north/south, bracketed cornice, rear chimney, west frame entry addition. Front east.

## Match decision

Chosen GERS `2fa44fb7-1d2a-445a-a03d-94e8cb695e28` v4, score 33.3, dist 6.7 m,
area 90.8 m², sources Microsoft ML Buildings. score 33.3 dist 6.7m, margin 17.4; 11.2x8.2m vs documented 11.3x7.6m. Identity confident nearest/address.
Anchor = footprint ring vertex-mean (-93.24558100, 45.58346365), never the NRHP point
(-93.24569582699996, 45.58337477100008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.2×8.2 m block on footprint axes
   (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 4.3 m / total 6.1 m from nomination form and
photo proportion. Gaps/inference: Bell simplified; west addition within footprint not separate. Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient
(except text-only label above where stated).

## Judge reviews

# Judge review — isanti 80002076

Judge: mn16j (separate judge, did not sculpt; session 56ca4466-4153-498f-ba53-1d9c543e3f2a). Evidence: nomination Section 7 + Photos from cache-mn16 (text-only where README labels it), README match decision, render of candidate.gltf vs photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 4/4/4/3.5/4 = 3.90
Verdict: PASS
Largest discrepancy: west frame entry addition only a rear door; buff brick too tan and roof hip plainer than photo
footprintProblem: none

Critique: One-story 3x4-bay school, central east pavilion/door flanked by arched windows, four arched windows per side, open bell tower on posts with bell, concave-look pyramidal cap, flagpole and rear chimney present. Detail: regular arches, bell/flagpole correct silhouette.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; HELD models need a fix round addressing the largest discrepancy, then separate re-judge.
