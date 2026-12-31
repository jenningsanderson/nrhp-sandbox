---
nrhp_ref: '70000318'
name: Eureka Masonic College
state: mississippi
county: holmes
city: Richland
address: On MS 17
gers_id: d64e170b-66ec-4d4d-95a2-57c6e00e34ca
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; footprint is 22.4x4.7 m sliver, model deliberately not shrunk
  to it; rematch required
lon: -89.98603372
lat: 32.9733949
eave_height_m: 6.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/70000318.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/70000318.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/70000318
sculpt: sculpt.py
anchor:
  lon: -89.98603372
  lat: 32.9733949
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000758f6cae1a7f56c0fe2ac0779b7c4040ec04ea831b7f56c0e0e302869b7c40400a91c2ab1b7f56c0dd6cbdf0947c40405d7bb0d61a7f56c0fbb37ae2947c4040758f6cae1a7f56c0fe2ac0779b7c4040
  bbox:
  - -89.9860639
  - 32.9732936
  - -89.9860035
  - 32.9734962
publishable: false
footprint_problem: wrong-shape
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
    iteration continues; footprint is 22.4x4.7 m sliver, model deliberately not shrunk
    to it; rematch required
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 70000318 — Eureka Masonic College

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Rob Morris Little Red Schoolhouse: two-story red brick Federal-influenced building documented 60x30 ft (18.3x9.1m), two classrooms downstairs, one room upstairs, fireplaces on east/west walls both floors, wood-shingle roof, reconstructed shutters and stair, restored upper west windows; photos show side-gable brick block with end chimneys and regular sash.

## Match decision

Chosen GERS `d64e170b-66ec-4d4d-95a2-57c6e00e34ca` v4, score 0.0, dist 48.0 m,
area 106.1 m², sources Microsoft ML Buildings. Nearest footprint 48.0m (33.7m from published coordinates 32.97361,-89.98639), score 0, but only a 22.4x4.7m/106m2 N-S sliver that cannot cover the documented 18.3x9.1m building; 174m2 and 188m2 houses 136-249m S rejected as roadside houses, not the college. Model built to documented dimensions centred on the nearest footprint anchor; footprint problem flagged, identity assumptive.
Anchor = footprint ring vertex-mean (-89.98603372, 32.9733949), never the NRHP point
(-89.98648360499999, 32.97373642800005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.3×9.1 m frame (u at 90°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 6.6 m / total 9.2 m from nomination/photo
proportion. Held/identity flags: assumptive identity; footprint sliver does not cover documented building. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Reconstructed shutters added to all documented windows (front both floors, rear, and sides — was lower front only), reconstructed stair given cheek walls and a wider read, door surround added. Regression/detail: regular sash rhythm retained, no invented detail. Largest discrepancy is the footprint itself: the 22.4x4.7 m sliver does not cover the documented 60x30 ft building — model deliberately not shrunk to the sliver; rematch still required and flagged, no index edit in this round.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Eureka Masonic College (70000318)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 4
- Openings/bays: 3
- Features: 3
- Materials/colour: 4
- Footprint fit: 2

Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
footprintProblem: too-small

Largest discrepancy: Model correctly uses documented 60x30 ft dimensions, but the Overture footprint is a 22.4x4.7 m sliver that does not cover the building, so placement/footprint fit fails.

## Evidence comparison

Two-story red brick Federal-influenced schoolhouse, side gable, end chimneys, regular sash, reconstructed shutters/stair; model matches massing, chimneys, sash and brick palette from photos.

## Specific fix instructions

1. Rematch to a footprint covering the documented building; do not shrink model to the sliver.
2. Add shutters to all documented windows and the reconstructed stair.

## Regression / detail pass

Window rhythm regular; no invented detail, footprint is the defect.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Shutters on all documented windows, reconstructed stair with cheek walls and door surround added; regular sash rhythm, side gable, end chimneys and red-brick palette correct, no invented detail. Model correctly not shrunk to the sliver, but footprint fit fails until rematched.

Scores (footprint/massing/openings/materials/detail): 2/4/3/4/3. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 2/4/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Overture footprint is a 22.4x4.7 m sliver that does not cover the documented 60x30 ft building; rematch required.
footprintProblem: too-small
