---
nrhp_ref: '02000210'
name: Acona Church, Cemetery, and School
state: mississippi
county: holmes
city: Lexington
address: MS 17
gers_id: 9a972115-614c-4cc9-85cb-1f0123ecb180
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; school/identity flagged by judge and fixer; identity not fully
  resolved
lon: -90.01971345
lat: 33.26855432
eave_height_m: 6.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000210.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000210.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000210
sculpt: sculpt.py
anchor:
  lon: -90.01971345
  lat: 33.26855432
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b5c93c4d418156c0bc48579f61a24040b3ebde8a448156c0b69f8cf161a2404095bb2aab448156c0826a285a5ea240409799886d418156c01dd3c9085ea24040b5c93c4d418156c0bc48579f61a24040
  bbox:
  - -90.0198162
  - 33.2684947
  - -90.0196107
  - 33.268614
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues; school/identity flagged by judge and fixer; identity not
    fully resolved
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000210 — Acona Church, Cemetery, and School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Two-story frame weatherboard church, vernacular late Greek Revival, medium-pitched front-hipped roof, boxed eaves, west integral two-story porch on chamfered posts with balusters, two ground doors and upper door, south/north elevations six bays with five 6/6 windows per level, rear two windows per level, stone piers. Separate one-story L-shaped school and cemetery east are contributing but not modelled.

## Match decision

Chosen GERS `9a972115-614c-4cc9-85cb-1f0123ecb180` v4, score 0.0, dist 68.6 m,
area 224.7 m², sources Microsoft ML Buildings. Nearest footprint 68.6m NE, score 0 (distance), 224.7m2, 18.4x12.3m long axis E-W: west short facade and long side elevations fit the church; assumptive rural point offset flagged. 584.6m2 complex 154m N rejected as not the church plan.
Anchor = footprint ring vertex-mean (-90.01971345, 33.26855432), never the NRHP point
(-90.01896441599996, 33.26820496500005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.3×18.4 m frame (u at 90°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 6.8 m / total 9.4 m from nomination/photo
proportion. Held/identity flags: assumptive identity (68.6m, score 0); school/cemetery not modelled. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Integral two-story porch pulled inside the footprint depth under the main hip (walls shifted back, porch floors at both levels), square chamfered-read posts, lower balustrade with a centred stair gap, upper and side balustrades added. Regression/detail: five-window side rhythm and hip silhouette retained, no invented ornament. L-shaped school/cemetery still not modelled and identity still assumptive (68.6 m, score 0) — flagged, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Acona Church, Cemetery, and School (02000210)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 3
- Features: 3
- Materials/colour: 4
- Footprint fit: 2

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
footprintProblem: assumptive

Largest discrepancy: The integral two-story west porch is two flat slabs carried past the footprint edge on thin posts, with no lower balustrade or entrance stair read, where Photos 1-2 show a recessed porch with balusters at both levels under the main hip.

## Evidence comparison

Sec.7/README: two-story weatherboard, front-hipped roof, west two-story porch, five 6/6 windows per level on long sides, two per level at rear; model matches counts and hip, white wood palette right, but school/cemetery are omitted and identity is assumptive at 68.6 m.

## Specific fix instructions

1. Pull porch inside the footprint depth, add lower+upper balustrades, chamfered posts and a centred stair.
2. Model or explicitly flag the L-shaped school; verify identity before raising footprint score.

## Regression / detail pass

Bay rhythm regular; no invented ornament. Silhouette hip correct, porch slabs are the detail error.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Stage-5 porch now sits inside the footprint under the front hip with balustrades at both levels, a centred stair gap and square posts; five-window side rhythm and hip silhouette retained, windows regular, no invented ornament. Model itself is credible, but identity is unresolved and half the listed complex is missing.

Scores (footprint/massing/openings/materials/detail): 2/4/3/4/3. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 2/4/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Assumptive identity (68.6 m, score 0) and the contributing L-shaped school/cemetery remain unmodelled.
footprintProblem: assumptive
