---
nrhp_ref: '87000604'
name: Newell Rogers House
state: mississippi
county: jones
city: Laurel
address: 706 N. Sixth Ave.
gers_id: 4a6fbaa9-b08d-4c74-bc85-5c19e7e7a95d
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.13351877
lat: 31.69699873
eave_height_m: 7.2
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000604.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000604.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000604
sculpt: sculpt.py
anchor:
  lon: -89.13351877
  lat: 31.69699873
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000000c4169038b4856c02ec5faab6cb23f4024f900938a4856c034cae9a16cb23f405a828c808a4856c028113c1977b23f40a0fa07918c4856c03a7c2d4377b23f406b717ca38c4856c087c844a56cb23f40d0f46d1c8c4856c08dcd339b6cb23f4018d2e1218c4856c0534b299e69b23f40541edd088b4856c035d6598869b23f400c4169038b4856c02ec5faab6cb23f40
  bbox:
  - -89.1335839
  - 31.6969228
  - -89.1334535
  - 31.6971323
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

# 87000604 — Newell Rogers House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1909 two-story eclectic Neo-Classical/Mediterranean, poured-concrete walls with tinted cement coating, full basement/finished attic, gabled tile roof, outside-end chimneys, wide bracketed eaves, three-bay east facade, stucco belt courses, centre entry porch with wrought-iron panel columns/balcony, double-leaf glazed doors/semicircular light, keystoned surround, 8/8 and 6/6 sash with shutters, quarter-round attic windows flanking chimneys, two-story south side porch with Tuscan lower columns/wrought-iron upper, rear latticed porch.

## Match decision

Chosen GERS `4a6fbaa9-b08d-4c74-bc85-5c19e7e7a95d` v4, score 38.0, dist 2.0 m,
area 246.0 m², sources Microsoft ML Buildings. Score 38.0, dist 2.0m, 246.0m2, 23.1x11.9m N-S long axis; adjacent 318.5m2 building N rejected as carriage house/other. Assumptive margin flagged.
Anchor = footprint ring vertex-mean (-89.13351877, 31.69699873), never the NRHP point
(-89.13360105899994, 31.697130816000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.1×11.9 m frame (u at -90°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 7.2 m / total 10.8 m from nomination/photo
proportion. Held/identity flags: assumptive margin (score 38). Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

South two-story porch rebuilt inside the footprint (main block shifted) with floors, Tuscan lower and wrought-iron upper columns and both-level rails; entry porch/balcony enlarged to the facade centre with semicircular light, shutters and belt courses; tile roof colour muted so it no longer dominates the stucco. Regression/detail: three-bay east facade retained. Assumptive margin still flagged, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Rogers, Newell, House (87000604)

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

Largest discrepancy: South two-story porch is two roof slabs outside the footprint on thin posts, and the entry porch/balcony with wrought-iron columns is miniaturised; tile roof colour dominates the stucco house.

## Evidence comparison

1909 two-story concrete/stucco, gabled tile roof, end chimneys, bracketed eaves, three-bay east facade, belt courses, quarter-round attic windows; model has massing, chimneys, brackets, disc windows and stucco/tile palette; match margin assumptive.

## Specific fix instructions

1. Rebuild south porch inside footprint with Tuscan lower/wrought-iron upper columns and floors.
2. Add keystoned entry surround, semicircular light, shutters and belt courses.

## Regression / detail pass

Openings regular; porch slabs outside footprint hurt fit and detail.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

South two-story porch rebuilt inside the footprint with Tuscan lower/wrought-iron upper columns and both-level rails; semicircular light, shutters and belt courses added, three-bay east facade retained. Character detail remains thin against the documented eclectic house; assumptive margin flagged.

Scores (footprint/massing/openings/materials/detail): 3/3/3/4/3. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Entry porch/balcony still reads as a floating slab and the tile roof dominates the stucco mass in render.
footprintProblem: assumptive
