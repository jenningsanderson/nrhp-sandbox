---
nrhp_ref: '85000904'
name: Lavender, Bryan, House
state: north-carolina
county: jones
city: Pollocksville
address: Off US 17 South of Trent River Bridge
gers_id: 99bb6072-d5c9-44fe-9c7d-17129d235e6d
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity_held assumptive <=25m score 25.2<34
lon: -77.2191318875
lat: 35.0086435375
eave_height_m: 6.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000904.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000904.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000904
sculpt: sculpt.py
anchor:
  lon: -77.2191318875
  lat: 35.0086435375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000149a7f4f074e53c075029a081b81414079a40bfb074e53c0bee8e1ba188141406e162f16064e53c01e25654117814140210cf269044e53c033c51c041d8141400fb2d1de054e53c0f17332271e8141405602733e064e53c0df98afdc1c8141404a404cc2054e53c00389377c1c814140b54fc763064e53c0221ee4501a814140149a7f4f074e53c075029a081b814140
  bbox:
  - -77.2192371
  - 35.0085222
  - -77.2190194
  - 35.0087327
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues; identity_held assumptive <=25m score 25.2<34
  sculptor_agent: 8fbb0c44-13e6-4248-b549-72bc8d9f96ff ncD2
  judge_agent: 950d89df-26a6-4f4b-8460-3fce9e424c0d J3 independent (did not sculpt)
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000904 — Lavender, Bryan, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

Cache-shared NPS PDFs are not-digitized placeholders. Substitute: NC HPO nomination JN0040 Section 7 text read via web extract (c.1825 two-story three-bay Federal frame, gable parallel to road, brick-pier foundation, concave-shoulder north-gable chimney, two-tier engaged west porch enclosed at north end with exterior stair, rear one-story shed, kitchen attached to north end in 1950s, asymmetric front with 6/9 sash below and central 6/6 + panel doors above). No photos viewed; colours inferred. Substitute: https://files.nc.gov/historic-preservation/nr/JN0040.pdf

## Match decision

Chosen score 25.2, dist 14.8 m, area 193.5 m2, Overture floors=2. Runner-up 22.2, dist 17.8 m, area 45.7 m2 rejected as outbuilding-scale, not a two-story house. Assumptive nearest <=25 m match. Footprint is L-shaped with 21.7 m span along u: main house modelled in the deeper southern block, long one-story north wing modelled as attached kitchen/additions; that wing's extent is footprint-driven and flagged. Identity flagged for judge.
Anchor = footprint ring vertex-mean (-77.2191318875, 35.0086435375), never the NRHP point
(-77.21902549599997, 35.00884761800006).

## Model / stages / palette / heights

1. Massing: main two-story block u -11.7..-3.2 (u at 64 deg NNE), gable ridge along u, rear shed, double-tier west porch with enclosed north end, one-story north wing.
2. Openings: asymmetric three-bay front per nomination, gable windows, wing windows/door.
3. Refinement: north-gable chimney, porch posts/rail, cornice band, steps.

Main eave 6.2m, ridge 8.4m inferred from documented two stories + gable parallel to road; Overture height 3.10m (2 floors) not used. Palette wall [0.92, 0.89, 0.81, 1], roof [0.38, 0.39, 0.4, 1], accent [0.18, 0.24, 0.28, 1]
(inferred where noted above). Gaps/inference flagged in held_reason and above; unseen
elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 85000904 (independent judge J3)

Scores: 3/3.5/3/3/2.5 = 3.0
Verdict: HELD
Largest discrepancy: 13 m one-story north wing dominates the c.1825 two-story house on an assumptive match; wing extent is footprint-driven, not documented, and it swallows the north-gable chimney junction
footprintProblem: unsure-match

Order: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Critique (evidence-based)

Massing: two-story three-bay main block, gable parallel to road, rear shed and double-tier west porch with enclosed north end all present, but the attached-kitchen wing (u -3.2..9.8, 7 m deep) is longer than the main house and reads as the principal volume in the render. Openings: asymmetric front correctly encoded (6/9 below, central 6/6 + panel doors above); wing windows are invented rhythm. Features: concave-shoulder chimney simplified to a plain stack at the wing junction, porch posts/rail present, exterior stair not legible. Materials: cream frame/grey roof inferred, no photos viewed — honestly flagged. Footprint: score 25.2 assumptive <=25 m match, L footprint filled by construction; identity and wing scale unverified, hence fit <3.

## Regression / detail check

Regression/detail: windows regular, no overlapping complexity; silhouette check — chimney present at north gable (not a spire/finial), no signage/dormers invented. Detail defect is scale, not ornament: enclosed porch end and wing merge into one long mass.

## Independence / evidence basis

Independent judge J3; did not sculpt this building and made no sculpt.py/README edits.
Evidence is text-only: NPS PDFs not digitized, substitute nomination Section 7 text as
summarised in README/sculpt.py docstring; no nomination photos viewed, so colour/detail
scores cap accordingly. Candidate rendered with pipeline/render_gltf_png.py and viewed
against that text. Critical identity check applied to the match reasoning in README.
