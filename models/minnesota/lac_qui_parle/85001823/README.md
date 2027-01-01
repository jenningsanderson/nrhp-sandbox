---
nrhp_ref: '85001823'
name: Madison Carnegie Library
state: minnesota
county: lac_qui_parle
city: Madison
address: 401 6th Ave.
gers_id: fbaeae23-b774-402d-a34c-596af03f541a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.19359413
lat: 45.0124493
eave_height_m: 5.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001823.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001823.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001823
sculpt: sculpt.py
anchor:
  lon: -96.19359413
  lat: 45.0124493
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000051ddb7b5600c58c0894e852e9781464057e2a6ab600c58c08d19f2199a8146406c96cb46670c58c0874215489a814640b98f3754670c58c00ceb2175968146402c126e8d630c58c072f8495a96814640d913138a630c58c0e884d0419781464051ddb7b5600c58c0894e852e97814640
  bbox:
  - -96.1938067
  - 45.0124009
  - -96.1934003
  - 45.0125208
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001823 — Madison Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed unless labelled text-only)

1905-06 one-story basically square Classical Revival Carnegie library, tan/dark-brown brick, Kasota limestone trim, flat roof with low polygonal iron-covered dome, projecting entrance bay with full pediment on paired Ionic columns on tall brick stoop, rounded-arch entrance with leaded transom, rectangular double-hung windows, brick pilasters, dentilled cornice, ball finials, limestone watertable. Front east.

## Match decision

Chosen GERS `fbaeae23-b774-402d-a34c-596af03f541a` v4, score 90.0, dist 0.0 m,
area 371.0 m², sources Microsoft ML Buildings. score 90.0 point-in-footprint BUT footprint 31.8x13.3m is merged westward; documented square library is east ~13.6x12.7m portion containing NRHP point, modelled only that portion. identity_held merged footprint.
Anchor = footprint ring vertex-mean (-96.19359413, 45.01244930), never the NRHP point
(-96.19348420199998, 45.01250736600008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.6×13.3 m block on footprint axes
   (u east, v north), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/tower/steps/signage masses as documented; lettering not modelled.

Heights eave 5.2 m / total 7.4 m from nomination form and
photo proportion. Gaps/inference: Merged footprint west extension not modelled; dome polygonal simplified cone; lettering not modelled. Unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos were sufficient
(except text-only label above where stated).

## Judge reviews

# Judge review — lac_qui_parle 85001823

Judge: mn16j (separate judge, did not sculpt; session 56ca4466-4153-498f-ba53-1d9c543e3f2a). Evidence: nomination Section 7 + Photos from cache-mn16 (text-only where README labels it), README match decision, render of candidate.gltf vs photo/text. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3.5/3/3.5/2 = 3.00
Verdict: HELD
Largest discrepancy: GERS footprint is merged westward (31.8m) while model is only east square library portion; pediment degenerate, dome is crude octagonal cone
footprintProblem: too-big
leaveOffMap: "merged footprint - modelled portion does not root in whole GERS footprint"

Critique: Square block, paired columns, tall stoop/steps, arched entry, rectangular windows, finial posts and low dome mass present. Kasota trim/dentils weak. Detail: regular windows, ball finials read as posts, no signage lettering.
Pass bar mean>=3.5, none<3, footprint>=3. Ship everything with quality noted; HELD models need a fix round addressing the largest discrepancy, then separate re-judge.
