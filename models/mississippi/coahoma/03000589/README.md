---
nrhp_ref: 03000589
name: John Clark House
state: mississippi
county: coahoma
city: Clarksdale
address: 211 Clark St.
gers_id: 517f7e70-82c2-4ffc-b99f-6c0237c3c56f
overture_version: 4
status: finished
held_reason: null
lon: -90.57425433
lat: 34.20679392
eave_height_m: 7.1
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000589.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000589.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000589
sculpt: sculpt.py
anchor:
  lon: -90.57425433
  lat: 34.20679392
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000001651137dbea456c0c9c6832d761a41400fed6305bfa456c074eaca67791a4140ebc891cec0a456c06fd16e99781a4140f140ae1ec1a456c07a5f4b7e7a1a414091d61874c2a456c0156cc8e4791a414091c2ab9bc1a456c0cafacdc4741a41401651137dbea456c0c9c6832d761a4140
  bbox:
  - -90.5743685
  - 34.2066885
  - -90.5741265
  - 34.2068632
publishable: true
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000589 — John Clark House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1859 two-story clapboard Greek Revival remodelled 1916 Colonial Revival, pressed-metal hip roof, denticulated frieze, three brick chimneys, brick piers, south three-bay porch with box columns/denticulated frieze/paneled balustrade and roof balustrade, centre double-leaf doors with sidelights/transom, 4/4 sash (four other first-floor bays, six second-floor with shutters), west facade centre pedimented bay with round vent and swan's-neck entrance.

## Match decision

Chosen GERS `517f7e70-82c2-4ffc-b99f-6c0237c3c56f` v4, score 10.7, dist 29.3 m,
area 257.7 m², sources OpenStreetMap, Microsoft ML Buildings. Nearest footprint, score 10.7, dist 29.3m, 257.7m2, 18.1x18.1m. Named Cutrer Mansion footprint 53.7m away (480.3m2) explicitly rejected: nomination says Clark House was moved to make room for Cutrer Mansion. Assumptive identity flagged.
Anchor = footprint ring vertex-mean (-90.57425433, 34.20679392), never the NRHP point
(-90.57461091099998, 34.20658418100004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.1×18.1 m frame (u at 180°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 7.1 m / total 9.8 m from nomination/photo
proportion. Held/identity flags: assumptive identity (score 10.7); Cutrer Mansion rejected. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Porch-roof balustrade completed around the sides, paneled lower balustrade with entry gap, and denticulated friezes added; west pedimented centre bay built as a projecting bay with triangular pediment, round vent and arched entrance surround; two front roof dormers and dark shutters at the front upper windows added. Regression/detail: six-bay upper rhythm retained, openings regular. Identity still assumptive (score 10.7, Cutrer Mansion rejected) — flagged, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Clark, John, House (03000589)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 4
- Openings/bays: 3
- Features: 3
- Materials/colour: 4
- Footprint fit: 3

Final scores: 4/3/3/4/3 = 3.40
Verdict: HELD
footprintProblem: assumptive

Largest discrepancy: South porch lacks its roof balustrade and paneled balustrade, and the west pedimented centre bay with round vent and swan's-neck entrance is absent, flattening both documented facades.

## Evidence comparison

1859/1916 two-story clapboard, pressed-metal hip, three chimneys, three-bay south porch, 4/4 sash; model has hip, chimneys, porch columns and sash rhythm, white wood palette right; identity assumptive (score 10.7).

## Specific fix instructions

1. Add porch roof+panel balustrades and denticulated frieze; add roof dormers seen in Photo 1.
2. Build west pedimented bay, round vent and entrance surround; add shutters.

## Regression / detail pass

Windows regular, no invented ornament; missing dormers/balustrade are silhouette losses.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Porch roof and paneled balustrades completed, denticulated friezes, west pedimented bay with round vent and arched surround, dormers and shutters added. Six-bay upper rhythm regular; hip silhouette and chimneys correct; white clapboard/pressed-metal palette right.

Scores (footprint/massing/openings/materials/detail): 3/4/4/4/4. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/4/4/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Identity remains assumptive (score 10.7, Cutrer Mansion rejected), though footprint size/plan fit the house.
footprintProblem: assumptive
