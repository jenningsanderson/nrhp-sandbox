---
nrhp_ref: '75001062'
name: Ricks Memorial Library
state: mississippi
county: yazoo
city: Yazoo City
address: 310 N. Main St.
gers_id: 13e293a4-f248-49f4-bac3-da30857e97d1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.41193095
lat: 32.84862648
eave_height_m: 7.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001062.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001062.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001062
sculpt: sculpt.py
anchor:
  lon: -90.41193095
  lat: 32.84862648
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000004d0faf905e9a56c0bf28417fa16c4040b7a8609e5f9a56c03c8ca438a26c40402d324b4c619a56c093bc84549b6c40402a2b97d75b9a56c04d1c2f93976c4040c0ed09125b9a56c0c388d8bb9a6c4040cb98277c5b9a56c057a4d3049b6c4040de510889599a56c083667c04a36c4040d13bbab65c9a56c0e14ed834a56c404048e2e5e95c9a56c0f3774a62a46c4040ac1a84b95d9a56c0c9b0e5f0a46c40404d0faf905e9a56c0bf28417fa16c4040
  bbox:
  - -90.4121886
  - 32.8483757
  - -90.4117148
  - 32.8487917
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

# 75001062 — Ricks Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

1900 Beaux Arts Classicism library, hydraulic pressed brick, terra-cotta trim, tin roof, central two-story pavilion with attenuated pilasters, entablature and Adamesque swags, slightly projecting central bay with cartouche/consoles, single-story semicircular portico of paired Tuscan Indiana-stone columns with balustrade, single-story wings flanking symmetrically, arched windows/door, large apsidal rear projection, 1/1 sash, 1970 single-story addition northwest.

## Match decision

Chosen GERS `13e293a4-f248-49f4-bac3-da30857e97d1` v4, score 27.1, dist 12.9 m,
area 1183.7 m², sources Microsoft ML Buildings. Published coordinates 32.84861,-90.41194 fall inside this 1183.7m2 footprint (score 27.1, dist 12.9m from NRHP point); 1106.7m2 footprint 10.3m N rejected as neighbouring institutional block. Footprint is oversize/merged for the 'not large' library; pavilion/wings/apse modelled within it and problem flagged.
Anchor = footprint ring vertex-mean (-90.41193095, 32.84862648), never the NRHP point
(-90.41194430399997, 32.84890360400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.5×30 m frame (u at -90°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 7.6 m / total 10.2 m from nomination/photo
proportion. Held/identity flags: assumptive identity; oversize merged footprint. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Semicircular portico enlarged to paired Tuscan columns on a true semicircle with entablature, roof and arc balustrade; attenuated pilasters with capitals, terra-cotta entablature band, swag medallions, larger cartouche, and wing pilasters/entablatures added. Regression/detail: arched opening rhythm retained, classical detail now at documented scale. Oversize/merged footprint still flagged — rematch outstanding, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Ricks Memorial Library (75001062)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 3
- Features: 2
- Materials/colour: 3
- Footprint fit: 2

Final scores: 3/3/2/3/2 = 2.60
Verdict: HELD
footprintProblem: too-big

Largest discrepancy: Semicircular paired-column portico, attenuated pilasters, Adamesque swags and terra-cotta trim are miniaturised/absent; wings are plain hip-roof bars inside an oversize merged outline.

## Evidence comparison

1900 Beaux Arts library: central two-story pavilion, single-story wings, apsidal rear, arched openings; model has pavilion/wings/apse/portico in plan, but ornament and scale hierarchy are lost.

## Specific fix instructions

1. Enlarge portico to documented semicircular paired Tuscan columns with balustrade.
2. Add pilasters, entablature, cartouche/consoles and terra-cotta trim; rematch footprint.

## Regression / detail pass

Arched openings regular; classical detail omission, not regression.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Semicircular portico enlarged to paired Tuscan columns with entablature and arc balustrade; pilasters, terra-cotta entablature, swag medallions and cartouche added at better scale, arched rhythm retained. Wings still read as plain hip-roof bars and footprint remains too big.

Scores (footprint/massing/openings/materials/detail): 2/3/3/4/3. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 2/3/3/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Oversize/merged footprint for the 'not large' library; rematch outstanding.
footprintProblem: too-big
