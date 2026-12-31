---
nrhp_ref: '94001305'
name: Prairie Plantation House
state: mississippi
county: coahoma
city: Clarksdale
address: 1545 Old River Rd.
gers_id: d0c0ca29-2611-4f13-9699-bedc4d415241
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.65372994
lat: 34.30634622
eave_height_m: 4.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001305.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001305.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001305
sculpt: sculpt.py
anchor:
  lon: -90.65372994
  lat: 34.30634622
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000008decef11d6a956c0034d3a8034274140ce99fe36d5a956c0738c1a02362741408688409ad6a956c06c393c29382741407aac74d2d6a956c0d2ea3fc637274140d37e106ed7a956c0adb200b738274140d9ae754ed8a956c0d837e62b3727414015cd5e11d7a956c026ad53403527414080b163c8d6a956c01a2dacc0352741402724e362d6a956c0cd7bf72235274140803e366ed6a956c0d985d50e352741408decef11d6a956c0034d3a8034274140
  bbox:
  - -90.6538273
  - 34.3062897
  - -90.6536386
  - 34.3064183
publishable: false
footprint_problem: too-small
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

# 94001305 — Prairie Plantation House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

C.1848 one-story single-pile two-room/centre-hall hipped-roof brick house, inside-end chimneys, original west facade central double-leaf door flanked by two windows each side, 1911 Neo-Classical porch central bay with six Tuscan columns, flat roof, denticulated cornice, small bracketed roof gable, corbeled chimneys; 1851 wood-frame rear ell with cross-hall south entrance and similar six-column porch/pergolas, late-19th-c. kitchen/dining wing perpendicular at east end and master bedroom wing north (wings beyond chosen core footprint, flagged).

## Match decision

Chosen GERS `d0c0ca29-2611-4f13-9699-bedc4d415241` v4, score 27.3, dist 12.7 m,
area 116.8 m², sources Microsoft ML Buildings. Nearest footprint, score 27.3, dist 12.7m, 116.8m2, 15.4x9.0m: original brick core only. 90.6m2 footprint 26.3m away rejected as dependency; 213.7m2 footprint 64.8m away not claimed without convergence. Ell/wings not in footprint, flagged.
Anchor = footprint ring vertex-mean (-90.65372994, 34.30634622), never the NRHP point
(-90.65350060199995, 34.306346337000036).

## Model / stages / palette / heights

1. Massing: footprint-rooted 15.4×9.0 m frame (u at 90°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 4.8 m / total 7.6 m from nomination/photo
proportion. Held/identity flags: assumptive identity (score 27.3); core-only footprint, ell/wings excluded. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Pyramid roof-gable mass replaced by a bracketed triangular gable with arched light; denticulated porch cornice and thicker Tuscan columns; documented kitchen/dining and bedroom wings and the ell porch/pergola now modelled with explicitly flagged indicative placement beyond the core-only footprint (existence documented, exact placement inferred). Regression/detail: core five-bay facade retained. Core-only footprint still flagged — rematch to a covering footprint outstanding, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Prairie Plantation House (94001305)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 3
- Features: 3
- Materials/colour: 4
- Footprint fit: 2

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
footprintProblem: too-small

Largest discrepancy: Chosen footprint is the brick core only: rear ell is modelled beyond it and the documented kitchen/dining and bedroom wings are omitted, so the listed complex is incomplete.

## Evidence comparison

C.1848 one-story hipped brick house, five-bay west facade, 1911 six-column Neo-Classical porch, corbeled chimneys, rear ell and later wings; model matches core, porch columns, chimneys and brick palette.

## Specific fix instructions

1. Rematch to a footprint covering ell/wings or model them with flagged placement.
2. Replace pyramid roof-gable mass with bracketed gable; denticulated porch cornice.

## Regression / detail pass

Core openings regular; incomplete complex is the fit defect.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Bracketed triangular roof gable with arched light replaces the pyramid mass, denticulated porch cornice and thicker Tuscan columns added, documented wings/ell porch now present with placement honestly flagged. Core five-bay facade retained, but footprint fit fails.

Scores (footprint/massing/openings/materials/detail): 2/3/3/4/3. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 2/3/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Core-only footprint: ell/wings modelled beyond it with indicative placement; rematch to a covering footprint outstanding.
footprintProblem: too-small
