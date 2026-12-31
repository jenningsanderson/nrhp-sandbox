---
nrhp_ref: '99001360'
name: Gov. Edmund F. Noel House
state: mississippi
county: holmes
city: Lexington
address: 315 North St.
gers_id: eebf3e93-28b9-4bb2-b334-a7f7ff14f464
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.05025485
lat: 33.11583387
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001360.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001360.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001360
sculpt: sculpt.py
anchor:
  lon: -90.05025485
  lat: 33.11583387
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000e4a08499368356c03978cb7ad68e40408a9466f3388356c02d6eed8ed68e40404eefe2fd388356c094597336d38e4040ae9e93de378356c09a5e622cd38e4040f57b07e4378356c03c003d68d18e4040a327c00b368356c030c84c58d18e4040fc2a0a05368356c0acf7657ad38e404049dcbea2368356c0bd344580d38e4040e4a08499368356c03978cb7ad68e4040
  bbox:
  - -90.0503535
  - 33.1157637
  - -90.0501721
  - 33.1159228
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99001360 — Gov. Edmund F. Noel House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Two-story wood-frame Queen Anne modified Neo-Classical facing west, irregular massing, hipped/gabled cementitious-slate roof, five-bay facade, two-story hip-roof porch centre/left with massive Ionic columns, Chippendale balcony and porte-cochere, projecting gabled ell right/south with tripartite windows and circular gable light, 6/1 sash with shutters, novelty-board siding, rear ells/additions, north gabled section with decorative shingles and circular vent.

## Match decision

Chosen GERS `eebf3e93-28b9-4bb2-b334-a7f7ff14f464` v4, score 25.6, dist 14.4 m,
area 219.0 m², sources Microsoft ML Buildings. Nearest footprint, score 25.6, dist 14.4m, 219.0m2, 17.4x16.8m; assumptive flagged, footprint may exclude some porch/addition area.
Anchor = footprint ring vertex-mean (-90.05025485, 33.11583387), never the NRHP point
(-90.05020535499995, 33.11604975200004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.8×17.4 m frame (u at 90°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 7.2 m / total 10.4 m from nomination/photo
proportion. Held/identity flags: assumptive identity (score 25.6). Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Two-story porch rebuilt inside the footprint with floors, hip roof, massive Ionic columns with capitals and a Chippendale balcony (dense balusters plus mid-rail); porte-cochere given a hip roof and entablature; shutters and novelty-board floor band added; gabled ell/north section rooflines retained as the differentiated masses. Regression/detail: five-bay rhythm retained, slab-on-stilts read removed. Assumptive identity still flagged, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Noel, Gov. Edmund F., House (99001360)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 3
- Features: 3
- Materials/colour: 4
- Footprint fit: 3

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
footprintProblem: assumptive

Largest discrepancy: Two-story porch and porte-cochere are slabs on stilts; massive Ionic columns and Chippendale balcony do not read, and gabled ell massing is muddled.

## Evidence comparison

Two-story Queen Anne/Neo-Classical, hipped/gabled roof, five-bay facade, two-story porch with porte-cochere, projecting south ell with tripartite windows/circular light, 6/1 sash; model has ell, porch tiers, porte-cochere, disc window and palette; identity assumptive, footprint may exclude porch.

## Specific fix instructions

1. Rebuild porch with massive columns, floors and Chippendale balcony rail; integrate porte-cochere roof.
2. Clarify south ell/north gabled section rooflines; shutters and novelty-board read.

## Regression / detail pass

Openings regular; slab porches are the construction-detail failure.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Two-story porch rebuilt inside the footprint with massive Ionic columns and Chippendale balcony, porte-cochere hip roof/entablature, shutters and novelty-board band added; five-bay rhythm retained and slab-on-stilts read reduced. Documented Queen Anne/Neo-Classical character still does not read clearly enough to pass.

Scores (footprint/massing/openings/materials/detail): 3/3/3/4/3. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Irregular ell/porch massing remains muddled in render and identity is assumptive (score 25.6).
footprintProblem: assumptive
