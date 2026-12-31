---
nrhp_ref: '05000623'
name: Mosely-Woods House
state: mississippi
county: yazoo
city: Yazoo City
address: 1461 Bell Rd.
gers_id: d9ad125b-6896-43c8-ada2-0737904f7627
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.43479838
lat: 32.82248188
eave_height_m: 4.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000623.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000623.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000623
sculpt: sculpt.py
anchor:
  lon: -90.43479838
  lat: 32.82248188
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000007c009c28d39b56c0112dc3c947694040cf712486d39b56c069b40bbc49694040695ec42dd59b56c02ee411dc486940404cd5873fd49b56c0a2dfade2436940401d8535dfd29b56c0b302e89c44694040b2fc5470d39b56c052c02ca3476940407c009c28d39b56c0112dc3c947694040
  bbox:
  - -90.4348864
  - 32.8223842
  - -90.4347456
  - 32.8225627
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000623 — Mosely-Woods House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

C.1860 one-story frame planter's cottage, Greek Revival, asphalt gabled roof, three brick end chimneys, full-width front porch recessed under main roof on six round Doric columns, five-bay facade with four 6/6 windows and central four-panel door with sidelights/transom, side elevations three bays, rear additions, weatherboard, brick foundation.

## Match decision

Chosen GERS `d9ad125b-6896-43c8-ada2-0737904f7627` v4, score 0.0, dist 48.2 m,
area 157.0 m², sources Microsoft ML Buildings. Nearest footprint 48.2m, score 0 (distance), 157.0m2, 17.8x9.9m; 47.4m2 building 76.7m away rejected as outbuilding. Assumptive rural point offset flagged.
Anchor = footprint ring vertex-mean (-90.43479838, 32.82248188), never the NRHP point
(-90.43540326599998, 32.82251651400003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.8×9.9 m frame (u at -69°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 4.6 m / total 7.2 m from nomination/photo
proportion. Held/identity flags: assumptive identity (48.2m, score 0). Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Roof lowered to the documented low gable (total 7.2->6.7 m) carried over the recessed porch as one slope, flat porch slab removed, six Doric columns thickened with capitals meeting the slope, sidelight/transom door read added; unevidenced rear-addition boxes beyond the footprint removed. Regression/detail: five-bay facade retained; shutters not added (not documented in the evidence summary). Identity still assumptive (48.2 m, score 0) — flagged.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Mosely--Woods House (05000623)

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

Largest discrepancy: Roof is too steep and hipped in read where Sec.7/photos show a low asphalt gable with the full-width porch recessed under the main roof on six Doric columns.

## Evidence comparison

C.1860 one-story frame cottage, five-bay facade, three end chimneys, side three bays, rear additions; model has five bays, columns, chimneys and weatherboard palette, but roof form and 48.2 m assumptive identity hold it back.

## Specific fix instructions

1. Lower roof to documented gable pitch and carry it over the porch as one slope.
2. Thicken Doric columns, add sidelight/transom door read and shutters if documented.

## Regression / detail pass

Bay rhythm correct; rear-addition boxes are complexity without clear evidence.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Six thickened Doric columns with capitals, sidelight/transom door and removal of unevidenced rear boxes improve the five-bay facade, and windows stay regular. But the render's roof pitch/form still dominates the one-story cottage and identity is unresolved.

Scores (footprint/massing/openings/materials/detail): 2/3/3/4/3. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 2/3/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Assumptive identity (48.2 m, score 0); roof still reads steep/hipped rather than a low gable over the recessed porch.
footprintProblem: assumptive
