---
nrhp_ref: 05001558
name: Afro-American Sons and Daughters Hospital
state: mississippi
county: yazoo
city: Yazoo City
address: 8th St. and Webster Ave.
gers_id: cb3ea107-51d0-483b-b24a-f0ef70894107
overture_version: 4
status: finished
held_reason: null
lon: -90.40092723
lat: 32.85644911
eave_height_m: 4.8
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001558.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001558.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001558
sculpt: sculpt.py
anchor:
  lon: -90.40092723
  lat: 32.85644911
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000441c469ca99956c0e03f27ce9b6d40409df17d71a99956c003722e6a9c6d4040f3ea77bca49956c02f4503c2986d404077bb5e9aa29956c0e9656f84a06d40407c163a65a49956c06cb41ce8a16d40402269dc40a69956c02e5338279b6d4040c2b92b60a79956c0d4635b069c6d404040ca3e7ea59956c059b9bcdea26d4040f842b74da79956c0c4c59b46a46d40409e222ccfa89956c04441dfcc9e6d40404f7c105dab9956c0010462c8a06d40400ec1ccd2a99956c004392861a66d4040fcc2d08fab9956c08c8cc4baa76d404036be405aad9956c0548cf337a16d4040368d92fcad9956c08acdc7b5a16d404095641d8eae9956c0ae9575a49f6d4040441c469ca99956c0e03f27ce9b6d4040
  bbox:
  - -90.401279
  - 32.8562243
  - -90.4005495
  - 32.8566812
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001558 — Afro-American Sons and Daughters Hospital

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1928 hospital enlarged 1935: one-story brick-veneer, hipped asbestos-shingle roof, originally U-plan around north courtyard, enlarged east to E-plan, main entrance centre rear block facing north into courtyard with modest portico, secondary courtyard doors, emergency/service entrances, 6/6 wood sash singly and in clusters, brick foundation. Nurses' residence at rear non-contributing, not modelled.

## Match decision

Chosen GERS `cb3ea107-51d0-483b-b24a-f0ef70894107` v4, score 39.8, dist 0.2 m,
area 1245.5 m², sources Microsoft ML Buildings. Score 39.8, dist 0.2m, 1245.5m2, 60.5x32.1m 17-point outline consistent with E/U hospital plan.
Anchor = footprint ring vertex-mean (-90.40092723, 32.85644911), never the NRHP point
(-90.40104519999994, 32.85634183700006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 60.5×32.1 m frame (u at -22°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 4.8 m / total 7.4 m from nomination/photo
proportion. Held/identity flags: none beyond unjudged. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Courtyard and outer elevations populated with clustered 6/6 sash at photo scale (inner wing faces, centre-wing sides, wing fronts/ends), secondary courtyard doors added, central portico rebuilt with entablature, hipped roof and four columns, brick foundation band added around the E-plan blocks. Regression/detail: E-plan regularity retained, openings evenly spaced, no invented ornament. Footprint fit was 4.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Afro-American Sons and Daughters Hospital (05001558)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 4
- Openings/bays: 2
- Features: 2
- Materials/colour: 4
- Footprint fit: 4

Final scores: 4/2/2/4/4 = 3.20
Verdict: HELD
footprintProblem: none

Largest discrepancy: The E-plan reads, but windows are sparse pinpricks and the central courtyard entrance portico is not readable, so the hospital elevations look blank against the photos.

## Evidence comparison

1928/1935 one-story brick-veneer, hipped roof, U enlarged to E around north courtyard, 6/6 sash singly/clustered; plan, hip roofs and brick palette are right, footprint strong.

## Specific fix instructions

1. Populate all courtyard and outer elevations with clustered 6/6 sash at photo scale.
2. Build the modest central portico and secondary courtyard doors; add brick foundation band.

## Regression / detail pass

Plan regularity good; blank walls are an omission, not a regression, but openings score suffers.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

E-plan around the north courtyard and hipped roofs read clearly; clustered 6/6 sash, secondary courtyard doors, entablatured central portico on four columns and brick foundation band added. Openings evenly spaced, no invented ornament; brick-veneer palette correct.

Scores (footprint/massing/openings/materials/detail): 4/4/3/4/3. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Openings still read small/sparse on the long outer elevations at render scale.
footprintProblem: none
