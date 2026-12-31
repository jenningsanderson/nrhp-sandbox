---
nrhp_ref: '11000474'
name: Rosedale Plantation
state: mississippi
county: yazoo
city: Vaughan
address: 5302 Bend Rd.
gers_id: 5c1c6384-530d-4992-a838-ff0b78694f0c
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -90.06619
lat: 32.7955385
eave_height_m: 5.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000474.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000474.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000474
sculpt: sculpt.py
anchor:
  lon: -90.06619
  lat: 32.7955385
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000419ab1683a8456c0a04fe449d2654040419ab1683a8456c0dae55b1fd6654040fe0e45813e8456c0dae55b1fd6654040fe0e45813e8456c0a04fe449d2654040419ab1683a8456c0a04fe449d2654040
  bbox:
  - -90.066315
  - 32.79548
  - -90.066065
  - 32.795597
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 1739a6ce-3779-4a7f-bdeb-9bc23b4bf354
  judge_agent: 864393d5-c2ad-4fda-8817-a85c8d312cf7
  fix_agent: ede4b0c2-fcaa-46b3-baa4-3e97ba3eb7c3
  rejudge_agent: a1f57c0a-54e7-4ee5-b04b-90f98f4202b6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000474 — Rosedale Plantation

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

C.1891 Victorian cottage, steep gable roofs, pine weatherboard, six exposed chimneys, wrap-around shed porch on nine carved flat columns, 3000 sq ft, 12-ft ceilings, 6/6 sash with shutters, primary elevation south, main block with west addition slightly forward and east addition recessed, ell north of east addition, carved cornice, central door with transom.

## Match decision

Chosen GERS `5c1c6384-530d-4992-a838-ff0b78694f0c` v4, score 0.0, dist 112.4 m,
area 303.8 m², sources Microsoft ML Buildings. Nearest isolated footprint 112.4m, score 0, 303.8m2, 23.3x13.1m E-W; 130.7m2 building 159.1m away rejected as carriage-house/garage. Assumptive rural point offset flagged.
Anchor = footprint ring vertex-mean (-90.06619, 32.7955385), never the NRHP point
(-90.06749999999994, 32.79529000000008).

## Model / stages / palette / heights

1. Massing: footprint-rooted 23.3×13.1 m frame (u at 180°,
   front at +v), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 5.2 m / total 9.4 m from nomination/photo
proportion. Held/identity flags: assumptive identity (112.4m, score 0). Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Wrap-around shed porch rebuilt with pitched shed roofs front and side, nine carved flat columns read as flat posts with capital blocks, porch railings with entry gap, carved-cornice brackets and shutters at the 6/6 sash; addition and ell rooflines lowered/differentiated from the main steep gable. Regression/detail: chimney/window rhythm retained. Identity still assumptive (112.4 m) — flagged, no index edit.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Rosedale Plantation (11000474)

Independent judge (did not sculpt this model; retry after previous judge was lost in a restart — no partial JUDGE.md was present). Re-read nomination Section 7 evidence (README substitute evidence where the NPS PDF is unavailable/not digitized, as labelled), viewed nomination photos in the shared nps-cache, and re-rendered candidate.gltf at azimuths 0/90/180/270. Painter-sort diagonal artefacts of the simple renderer and its untextured wall colour were not penalised; palette judged from sculpt.py WALL/ROOF/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 3
- Features: 3
- Materials/colour: 4
- Footprint fit: 2

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
footprintProblem: assumptive

Largest discrepancy: Wrap-around shed porch is a front/side slab on thin posts; nine carved flat columns, carved cornice and shuttered 6/6 sash do not read, and additions merge into one bar.

## Evidence comparison

C.1891 Victorian cottage, steep gables, six chimneys, main block with forward west and recessed east additions and north ell; model has gables, six chimneys and addition offsets, weatherboard palette right; identity assumptive at 112.4 m.

## Specific fix instructions

1. Wrap porch roof/columns around documented sides with carved-column read and railing.
2. Differentiate addition rooflines/ell; add shutters and cornice band; verify identity.

## Regression / detail pass

Chimney/window rhythm plausible; porch simplification is main detail loss.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

## Independent re-judge (stage 5)

Independent re-judge (not sculptor, initial judge, or fixer). Read README.md evidence/match/stage-5 fix note and the initial verdict above, viewed rounds/render.png (painter-sort artefacts and untextured wall colour not penalised; palette from sculpt.py WALL/ROOF/TEXTURE), and verified candidate.gltf is identical to rounds/stage-5.gltf and that sculpt.py regenerates an identical candidate (run in a scratch copy; it only fails there on a post-write relative-path print outside the repo root). No NPS photo file was present in rounds/. Regression check: windows not over-complicated, no spire/statue-type silhouette confusion.

Wrap-around shed porch rebuilt with pitched roofs, nine flat carved-column reads with capitals, railings, cornice brackets and shuttered 6/6 sash; addition/ell rooflines differentiated from the steep main gable and six-chimney rhythm retained. Strong model, held on footprint identity alone.

Scores (footprint/massing/openings/materials/detail): 2/4/3/4/4. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 2/4/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Assumptive identity (112.4 m, score 0) remains unresolved.
footprintProblem: assumptive
