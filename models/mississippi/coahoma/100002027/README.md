---
nrhp_ref: '100002027'
name: Myrtle Hall Branch Library for Negroes
state: mississippi
county: coahoma
city: Clarksdale
address: 1109 State St.
gers_id: eac0c2fd-4f34-4cef-85bc-03df9c206913
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.5611605
lat: 34.1958405
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002027.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002027.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002027
sculpt: sculpt.py
anchor:
  lon: -90.5611605
  lat: 34.1958405
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000997e8978eba356c06519e258171941403a765089eba356c0e21de0490b194140b328eca2e8a356c012a27c410b19414012312592e8a356c0959d7e5017194140997e8978eba356c06519e25817194140
  bbox:
  - -90.561251
  - 34.195656
  - -90.56107
  - 34.196025
publishable: false
footprint_problem: wrong-shape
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

# 100002027 — Myrtle Hall Branch Library for Negroes

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1930 one-story brick library (historic NRHP name as listed), original gabled section east, 1967 one-story hipped-roof brick-veneer west/south addition, roughly T-shaped, asphalt shingles, wide cornice with returns, detached brick screen, covered porch on four wide brick piers, double-leaf metal glazed doors with transom, metal windows, west elevation blank, north triple windows, east original wing four 6/6 sash flanking infilled centre entrance, arched gable vent over triple 6/6. Nomination '100x120 ft' dimension inconsistent with photos/T-plan and not used.

## Match decision

Chosen GERS `eac0c2fd-4f34-4cef-85bc-03df9c206913` v4, score 17.3, dist 22.7 m,
area 666.0 m², sources Microsoft ML Buildings. Score 17.3, dist 22.7m, 666.0m2 rectangle 41.2x16.2m; smaller houses E rejected. Outline is simplified/merged (T-plan not resolved); assumptive identity flagged.
Anchor = footprint ring vertex-mean (-90.5611605, 34.1958405), never the NRHP point
(-90.56082499999997, 34.19573600000007).

## Model / stages / palette / heights

1. Massing: footprint-rooted 16.2×41.2 m frame (u at 180°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 4.6 m / total 7.4 m from nomination/photo
proportion. Held/identity flags: assumptive identity (score 17.3); simplified merged outline. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

T-plan re-proportioned inside the simplified rectangle (front hipped crossbar + original gabled stem, corners left empty instead of a long bar); covered porch pulled inside the footprint on four wide brick piers; detached screen rebuilt as piers/rails/slats; arched gable vent over triple 6/6, east four sash flanking the infilled entrance, and grouped north triples added. Regression/detail: openings regular, west blankness not contradicted. Wrong-shape footprint/assumptive identity still flagged, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Myrtle Hall Branch Library for Negroes (100002027)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 3
- Features: 2
- Materials/colour: 4
- Footprint fit: 2

Final scores: 3/3/2/4/2 = 2.80
Verdict: HELD
footprintProblem: wrong-shape

Largest discrepancy: T-plan is stretched into a long bar inside a simplified rectangle; covered porch on wide brick piers, detached screen and arched gable vent are weak/absent.

## Evidence comparison

1930 one-story brick library, gabled east section, 1967 hipped west/south addition, metal windows, blank west wall; brick palette and two roof forms are right, identity assumptive and outline simplified/merged.

## Specific fix instructions

1. Re-proportion to the documented T within a corrected footprint; build porch piers and screen.
2. Add arched vent over triple 6/6, east four sash flanking infilled entrance, north triples.

## Regression / detail pass

Openings regular; elongated massing is the main silhouette error.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

T re-proportioned inside the rectangle, porch on four wide brick piers, detached screen as piers/rails/slats, arched gable vent over triple 6/6 and grouped north triples added. Openings regular and west blankness respected, but the long-bar read persists in render.

Scores (footprint/massing/openings/materials/detail): 2/3/3/4/3. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 2/3/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Simplified merged rectangle does not resolve the documented T-plan; identity assumptive (score 17.3).
footprintProblem: wrong-shape
