---
nrhp_ref: '88001584'
name: Home Place
state: mississippi
county: yazoo
city: Benton
address: 2 mi. E of MS 433, S side of Midway to Ebeneezer Rd.
gers_id: 767644cd-1e18-494c-8dcc-095757bb3ce6
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.16066
lat: 32.8834915
eave_height_m: 4.9
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001584.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001584.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001584
sculpt: sculpt.py
anchor:
  lon: -90.16066
  lat: 32.8834915
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000190000001d93c5fd478a56c0ffd76fdc18714040c4c02962478a56c00140040b1671404099695611498a56c0f94212071a7140400aacd2cc498a56c0e77bfc9419714040392a37514b8a56c0fa62efc517714040f7f58df94a8a56c02aedc33016714040bb9289004c8a56c0ba0908f714714040745c8dec4a8a56c0d30f8f6912714040a5b5b3f9498a56c0673ff78a1371404022c08ea4498a56c073637ac212714040b138f7b2488a56c0de1335e213714040c9d6e9f6488a56c078769e1d157140408e791d71488a56c08466d7bd157140408ec1d4e0478a56c04f119667147140401d0c2bcb468a56c02b7d3210157140404d34a37a468a56c09cdcef50147140403682435e458a56c07e33d6a315714040adc9ae0f468a56c030624447177140409afffc63468a56c0b9bb181417714040655ccc2a478a56c0c5b18927167140409a6f8e84478a56c0dc07c5fb167140407dcf4884468a56c0003acc97177140409559ceef458a56c0ac21cc4818714040f48c7dc9468a56c0a5a0db4b1a7140401d93c5fd478a56c0ffd76fdc18714040
  bbox:
  - -90.1608888
  - 32.8833744
  - -90.1604839
  - 32.883615
publishable: false
footprint_problem: too-big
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
    iteration continues
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001584 — Home Place

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1858-59 1.5-story frame Greek Revival plantation house, weatherboard, asphalt gable roof, outside-end brick chimneys, three front gabled dormers, undercut full-width gallery on molded box columns with entablature, five-bay northwesterly facade, enclosed dog-trot centre bay with double-leaf glazed doors/transom/sidelights, 6/6 sash with shutters, rear shed porch enclosed, L-shaped rear wing/side porch east, side gabled addition west.

## Match decision

Chosen GERS `767644cd-1e18-494c-8dcc-095757bb3ce6` v4, score 30.0, dist 68.4 m,
area 519.6 m², sources Microsoft ML Buildings. Polygon-overlap candidate, dist 68.4m, 519.6m2, 36.8x22.8m 25-point outline; consistent with house plus gallery/additions merged. Assumptive identity and merged footprint flagged.
Anchor = footprint ring vertex-mean (-90.16066, 32.8834915), never the NRHP point
(-90.16122315204495, 32.88406773082265).

## Model / stages / palette / heights

1. Massing: footprint-rooted 36.8×22.8 m frame (u at 45°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 4.9 m / total 8.4 m from nomination/photo
proportion. Held/identity flags: assumptive identity; merged complex footprint. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Undercut gallery given a pitched roof under the main slope with entablature and molded box columns; dormers correctly oriented/enlarged; shutters and enclosed dog-trot sidelight/transom door read added; east L wing and west addition rooflines lowered so they no longer equalise the main block. Regression/detail: five-bay/dormer rhythm retained. Merged footprint still flagged, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Home Place (88001584)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 4
- Openings/bays: 3
- Features: 3
- Materials/colour: 4
- Footprint fit: 2

Final scores: 4/3/3/4/2 = 3.20
Verdict: HELD
footprintProblem: merged

Largest discrepancy: Undercut gallery is a flat entablature slab with no roof pitch read, and east/west additions equalise the main block inside a merged complex footprint.

## Evidence comparison

1858-59 1.5-story frame Greek Revival, gable roof, end chimneys, three front dormers, five-bay gallery facade, rear wing/additions; model matches dormers, chimneys, gallery columns, wings and weatherboard palette.

## Specific fix instructions

1. Pitch/extend gallery roof under main slope with molded box columns and entablature.
2. Differentiate L rear wing and west addition; add shutters and enclosed dog-trot door read.

## Regression / detail pass

Dormer/bay rhythm correct; merged footprint is the fit defect.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Undercut gallery given pitched roof, entablature and molded box columns; dormers correctly oriented, shutters and enclosed dog-trot door read added, east L wing/west addition lowered below the main block. Five-bay/dormer rhythm regular; weatherboard palette correct.

Scores (footprint/massing/openings/materials/detail): 2/4/3/4/3. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 2/4/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Merged complex footprint (519.6 m2) and assumptive identity remain unresolved.
footprintProblem: merged
