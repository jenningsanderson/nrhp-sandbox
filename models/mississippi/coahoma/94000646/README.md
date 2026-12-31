---
nrhp_ref: '94000646'
name: New Alcazar Hotel
state: mississippi
county: coahoma
city: Clarksdale
address: 127 Third St.
gers_id: cd56912c-01ad-408f-a2ed-acebc8f5fc5e
overture_version: 2
status: finished
held_reason: null
lon: -90.57374658
lat: 34.20166752
eave_height_m: 15.2
total_height_m: 16.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000646.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000646.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000646
sculpt: sculpt.py
anchor:
  lon: -90.57374658
  lat: 34.20166752
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005d8132d7b3a456c091c88855cd19414044f41032b5a456c045549742d619414052b7b3afbca456c0f361ac25d319414035a44055bba456c0d4957439ca1941405d8132d7b3a456c091c88855cd194140
  bbox:
  - -90.5740165
  - 34.2014839
  - -90.5734766
  - 34.2018512
publishable: true
footprint_problem: wrong-shape
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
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

# 94000646 — New Alcazar Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1914-15 four-story eleven-bay reinforced-concrete/brick-veneer hotel, Colonial/Classical Revival, U-plan with two-story lobby/mezzanine filling centre, flat roof/parapet, hip/flat lobby roof, south front on Third St, east side seven bays on Yazoo Ave, terra-cotta cornice/frieze, herringbone brick panels, tripartite windows, storefront level with terra-cotta Greek-fret cornice, centre recessed alcove entrance south.

## Match decision

Chosen GERS `cd56912c-01ad-408f-a2ed-acebc8f5fc5e` v2, score 50.6, dist 8.5 m,
area 1353.4 m², sources OpenStreetMap. Score 50.6, dist 8.5m, 1353.4m2, named 'New Alcazar Hotel', Overture floors=4; rectangle outline includes U courtyard/lobby, U massing modelled within it.
Anchor = footprint ring vertex-mean (-90.57374658, 34.20166752), never the NRHP point
(-90.57361805799997, 34.20147065000003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 43.3×31.4 m frame (u at -162°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 15.2 m / total 16.0 m from nomination/photo
proportion. Held/identity flags: simplified rectangle outline (U-plan within). Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Front windows rebuilt tripartite with terra-cotta surrounds/lintels and herringbone panels between floors; terra-cotta cornice/frieze with dentils and Greek-fret storefront band with dentils added; protruding entrance box replaced by a recessed alcove frame at the wall plane with the door set back. Regression/detail: eleven-bay rhythm retained and strengthened. Wrong-shape (rectangle incl. courtyard) footprint still flagged, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Alcazar Hotel, New (94000646)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 4
- Openings/bays: 3
- Features: 3
- Materials/colour: 3
- Footprint fit: 3

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
footprintProblem: wrong-shape

Largest discrepancy: Eleven-bay front reads, but tripartite windows are single slots, terra-cotta cornice/frieze and herringbone panels absent, and entrance alcove protrudes as a box.

## Evidence comparison

1914-15 four-story U-plan hotel, two-story lobby fill, flat parapet, seven-bay east side, storefront Greek-fret cornice; model has U, lobby hip, bay counts and brick palette inside simplified rectangle outline.

## Specific fix instructions

1. Make windows tripartite with terra-cotta surrounds; add cornice/frieze and herringbone panels.
2. Recess centre entrance alcove; storefront level with Greek-fret band.

## Regression / detail pass

Bay rhythm strong; ornament omission keeps features/materials at 3.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Tripartite front windows with terra-cotta surrounds, herringbone panels, dentiled terra-cotta cornice/frieze and Greek-fret storefront band added; entrance recessed as an alcove instead of a protruding box. Eleven-bay rhythm strengthened, windows regular at documented scale.

Scores (footprint/massing/openings/materials/detail): 3/4/4/4/3. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/4/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Simplified rectangle outline includes the U courtyard/lobby (wrong-shape footprint).
footprintProblem: wrong-shape
