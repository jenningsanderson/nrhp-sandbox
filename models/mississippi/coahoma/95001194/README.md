---
nrhp_ref: '95001194'
name: Yazoo and Mississippi Valley Passenger Depot
state: mississippi
county: coahoma
city: Clarksdale
address: Bounded by N. Edwards, Sharkey and Issaquena Aves., and the ICRR main track
gers_id: 2f2f15b6-1358-4b56-89d0-4d28aaaabe9c
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.57107142
lat: 34.2010799
eave_height_m: 5.4
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001194.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001194.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001194
sculpt: sculpt.py
anchor:
  lon: -90.57107142
  lat: 34.2010799
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000f2118cde84a456c024a188a0c519414019b3806495a456c0a77c6363b919414078d55e9f94a456c002e8418bb619414007be58ce94a456c02c39dd68b61941406d58535994a456c02c1103b8b4194140a54c6a6883a456c068d0d03fc1194140102ed3e583a456c0eaa8b40fc31941408df0f62084a456c0aebe15e4c2194140f2118cde84a456c024a188a0c5194140
  bbox:
  - -90.5716182
  - 34.2008276
  - -90.5705205
  - 34.2013436
publishable: false
footprint_problem: too-big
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

# 95001194 — Yazoo and Mississippi Valley Passenger Depot

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1926-27 one-story brick depot in three sections separated by two open breezeways with molded arches/cornices, multi-gabled roofs concealed by peaked/stepped parapet gables, cast-concrete coping, round-arched louvered gable ventilators, soldier-course frieze, concrete belt course/foundation, east freight/baggage section, central waiting/ticket section with observation bay south, west dining/office section, 3/1 sash, freight doors.

## Match decision

Chosen GERS `2f2f15b6-1358-4b56-89d0-4d28aaaabe9c` v2, score 28.1, dist 11.9 m,
area 1731.9 m², sources OpenStreetMap, Microsoft ML Buildings. Nearest footprint, score 28.1, dist 11.9m, 1731.9m2, 103.8x17.0m ENE-WSW; three sections/breezeways modelled within merged footprint. Assumptive flagged.
Anchor = footprint ring vertex-mean (-90.57107142, 34.2010799), never the NRHP point
(-90.57086562299997, 34.20096538900003).

## Model / stages / palette / heights

1. Massing: footprint-rooted 103.8×17.0 m frame (u at -152°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 5.4 m / total 7.8 m from nomination/photo
proportion. Held/identity flags: assumptive identity (score 28.1); merged footprint. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Stepped parapet gables raised on both long fronts to conceal the multi-gabled roofs, with cast-concrete coping and round-arch louvered vents on each; soldier-course frieze and concrete belt course added; breezeway openings arched with molded cornices. Regression/detail: three-section rhythm retained, roof-vs-parapet silhouette corrected. Merged footprint still flagged, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Yazoo and Mississippi Valley Passenger Depot (95001194)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 3
- Features: 3
- Materials/colour: 4
- Footprint fit: 2

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
footprintProblem: merged

Largest discrepancy: Three sections and breezeways read in plan, but gabled roofs are exposed where Sec.7 says multi-gabled roofs are concealed by peaked/stepped parapet gables; parapet detail only on one front.

## Evidence comparison

1926-27 one-story brick depot in three sections with two arched breezeways, observation bay, freight doors, 3/1 sash; model has sections, breezeway roofs/columns, parapet blocks, bay and brick palette inside one merged footprint.

## Specific fix instructions

1. Raise stepped parapet gables to conceal roofs on both long fronts; round-arch louvered vents.
2. Arch the breezeway openings with molded cornices; soldier-course frieze and belt course.

## Regression / detail pass

Section rhythm regular; roof-vs-parapet silhouette is the error.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Stepped parapet gables on both long fronts now conceal the multi-gabled roofs, with cast-concrete coping, round-arch louvered vents, soldier-course frieze, belt course and arched breezeways. Three-section rhythm regular; brick palette correct.

Scores (footprint/massing/openings/materials/detail): 2/3/3/4/3. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 2/3/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Merged footprint and assumptive identity (score 28.1); three sections still read as one long bar.
footprintProblem: merged
