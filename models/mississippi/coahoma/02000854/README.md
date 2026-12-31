---
nrhp_ref: 02000854
name: WROX Building
state: mississippi
county: coahoma
city: Clarksdale
address: 257 Delta Ave.
gers_id: 6c450310-56bd-4b71-bb52-f56abff15f43
overture_version: 2
status: finished
held_reason: null
lon: -90.57490755
lat: 34.20145927
eave_height_m: 11.4
total_height_m: 12.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000854.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000854.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000854
sculpt: sculpt.py
anchor:
  lon: -90.57490755
  lat: 34.20145927
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000090211164cea456c0df0fe445cb19414008b4cfbecda456c0a6c123e0c61941404aac318dcba456c00b11cbc1c7194140277dc62acaa456c076093d51c81941409fe40e9bc8a456c0ed399ff0c819414028525040c9a456c0bb473657cd19414090211164cea456c0df0fe445cb194140
  bbox:
  - -90.5750971
  - 34.2013817
  - -90.574744
  - 34.201579
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 02000854 — WROX Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

Commercial Hopson/WROX building documented 50x100 ft, three-story dark brick block, storefront ground floor with awning/signage, regular upper windows, flat roof with parapet; nomination OCR poor, bay rhythm from photos (regular commercial bays, exact count inference).

## Match decision

Chosen GERS `6c450310-56bd-4b71-bb52-f56abff15f43` v2, score 90.0, dist 0.0 m,
area 455.8 m², sources OpenStreetMap. Score 90 point-in-footprint, 455.8m2 matching 50x100 ft (464.5m2), 29.6x15.4m.
Anchor = footprint ring vertex-mean (-90.57490755, 34.20145927), never the NRHP point
(-90.57481096099997, 34.201494240000045).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.4×29.6 m frame (u at 17°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 11.4 m / total 12.0 m from nomination/photo
proportion. Held/identity flags: bay count inferred from photos (OCR-poor nomination). Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Upper windows enlarged to paired dark units filling each front bay (wide units on sides/rear) with lintels; ground floor rebuilt as full storefront glazing with a sloped awning and taller sign band; parapet cornice/coping band added. Regression/detail: regular commercial bay rhythm retained at photo scale, no invented ornament. Footprint fit was 4, no identity issue.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — WROX Building (02000854)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 2
- Features: 2
- Materials/colour: 4
- Footprint fit: 4

Final scores: 3/2/2/4/4 = 3.00
Verdict: HELD
footprintProblem: none

Largest discrepancy: Upper-floor windows are tiny isolated slots where photos show large paired/triple openings filling each bay of the dark three-story block; the storefront and awning barely read.

## Evidence comparison

Documented 50x100 ft three-story dark brick, storefront with awning/signage, flat parapet roof; massing and dark-brick WALL palette are right and footprint match is strong (score 90), but openings/features are under-scaled.

## Specific fix instructions

1. Enlarge upper windows to paired units per bay with lintels/sills; add parapet cornice band.
2. Rebuild ground floor as full storefront glazing with awning and sign band.

## Regression / detail pass

Regular commercial rhythm kept, but regularity at wrong scale; no spurious detail.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Enlarged paired upper windows with lintels, full storefront glazing, sloped awning, taller sign band and parapet cornice now read at photo scale. Regular commercial bays retained without over-complication; dark-brick palette correct; footprint match strong.

Scores (footprint/massing/openings/materials/detail): 4/3/4/4/3. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 4/3/4/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Plain flat-roof block massing remains generic, though it matches the documented 50x100 ft form.
footprintProblem: none
