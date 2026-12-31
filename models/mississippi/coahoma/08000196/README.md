---
nrhp_ref: 08000196
name: Bobo Senior High School Building
state: mississippi
county: coahoma
city: Clarksdale
address: 131 School St.
gers_id: b5aa0871-8efe-4bb4-9f27-bf928c4bef89
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.57864604
lat: 34.20002367
eave_height_m: 11.6
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000196.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000196.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000196
sculpt: sculpt.py
anchor:
  lon: -90.57864604
  lat: 34.20002367
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003aad80e703a556c007d2c5a695194140329fbd4406a556c01d812ed0a41941404109d8b30ca556c07d1f0e12a21941408948a8740ba556c07cdc12149a194140853e58c606a556c0215dc7139c194140cd35711706a556c0658c0fb397194140a7c013c40aa556c0e98a08b595194140543882540aa556c06770a5e8921941403aad80e703a556c007d2c5a695194140
  bbox:
  - -90.5789003
  - 34.1997958
  - -90.5783633
  - 34.2003422
publishable: false
footprint_problem: wrong-shape
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
  - 3.0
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

# 08000196 — Bobo Senior High School Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1929/1930 large three-story brick Gothic Revival school, U-shaped footprint, primary facade east on north-south axis, north wing larger (cafeteria/gym), south wing classrooms/theater, courtyard enclosed by two-story rounded-arch arcade, three east pavilions, limestone first floor, red brick upper floors, flat roof/parapet except shallow gable over gym, centre decorated bay with segmented-arch entrance, book cartouche, stepped pediment, paired/triple three-pane metal windows, concrete lintels/bands.

## Match decision

Chosen GERS `b5aa0871-8efe-4bb4-9f27-bf928c4bef89` v1, score None, dist None m,
area 1564.7 m², sources OpenStreetMap. Corrected match: 1564.7m2 U-notched outline 54.1m N, 53.6x37.1m. Top-score small houses (140-215m2, 10-32m) explicitly rejected: cannot be the large U-shaped three-story school. 748.8m2 building W rejected as newer school/other wing. Assumptive identity flagged.
Anchor = footprint ring vertex-mean (-90.57864604, 34.20002367), never the NRHP point
(-90.57867097999997, 34.19931655200003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 53.6×37.1 m frame (u at -72°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 11.6 m / total 13.2 m from nomination/photo
proportion. Held/identity flags: assumptive identity (corrected from top-score houses). Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

East facade rebuilt to read: limestone first floor as a band the windows sit over (was a slab hiding them), paired dark metal windows with concrete lintels at all three floors, end pavilions given their own paired windows and caps, centre pavilion cartouche panel/disc and segmented-arch entrance surround, stepped pediment lowered to the documented total. Regression/detail: eleven-bay rhythm and courtyard arcade retained. Footprint wrong-shape/assumptive identity still flagged, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Bobo Senior High School Building (08000196)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 2
- Features: 2
- Materials/colour: 3
- Footprint fit: 3

Final scores: 3/2/2/3/3 = 2.60
Verdict: HELD
footprintProblem: wrong-shape

Largest discrepancy: East primary facade has no readable three pavilions, centre decorated bay, segmented-arch entrance or limestone first floor; windows are sparse slots on a plain U block.

## Evidence comparison

1929/30 three-story brick Gothic Revival U-plan, courtyard arcade, flat parapet with gym gable; model has U, courtyard arches and gym gable, but simplified-U footprint and missing facade hierarchy dominate.

## Specific fix instructions

1. Build east pavilions, stepped centre pediment, cartouche panel and arched entrance.
2. Add limestone first-floor band and paired/triple metal windows with concrete lintels on all elevations.

## Regression / detail pass

Arcade rhythm present; regular windows too small/sparse, Gothic detail absent.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Limestone first-floor band, paired metal windows with concrete lintels on all floors, end-pavilion windows/caps, cartouche and segmented-arch entrance are now present, and the eleven-bay rhythm and courtyard arcade are retained. Gothic Revival character and pavilion projection remain under-modelled; footprint shape/identity still flagged.

Scores (footprint/massing/openings/materials/detail): 3/3/4/3/3. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: East facade hierarchy (three pavilions, centre decorated bay) still reads weakly on a simplified-U block.
footprintProblem: wrong-shape
