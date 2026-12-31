---
nrhp_ref: '82000326'
name: Nampa American Legion Chateau
state: idaho
county: canyon
city: Nampa
address: 1508 2nd St., S.
gers_id: 9cf294b7-b083-4861-8aff-c4cacb78f62b
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: none
identity_confidence: high
lon: -116.5571505
lat: 43.575898
eave_height_m: 4.0
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000326.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000326.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82000326
sculpt: sculpt.py
anchor:
  lon: -116.5571505
  lat: 43.575898
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e014562aa8235dc0aa0a0dc4b2c94540b1f84d61a5235dc05bd1e638b7c94540983446eba8235dc01d03b2d7bbc945407fbe2d58aa235dc024287e8cb9c94540e6eb32fca7235dc0a3b1f677b6c9454044c02154a9235dc0ebc5504eb4c94540e014562aa8235dc0aa0a0dc4b2c94540
  bbox:
  - -116.557272
  - 43.575768
  - -116.556969
  - 43.576045
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82000326 — Nampa American Legion Chateau

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate), `stage-5.gltf` (judge fix), `stage-6.gltf` (= candidate, judge fix).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent re-judge of stage 6. Judge scores in JUDGE.md are for stage 3.

## Evidence (Section 7 read; Photos viewed)

one-story stucco L-shaped, round corner entrance tower two-story conical roof spear finial bracket eaves, longer 76x31ft wing lateral to Second, 65x24ft forward wing, wings ridge lateral, ends hipped around end-wall dormers miniature dovecoted gables, large multi-light casements end walls, eyebrow vents, double concrete chimney spiral pots, 8-over-8 sash widely spaced, tower tall narrow diamond-pane windows, fictive round arch medallion over rectangular door diamond lights, round stoop rails. Photo view from west.

## Match decision

point-in L outline score90 area320m2, wings documented total matches L footprint 23.4x20.3m.
Anchor = footprint ring vertex-mean (-116.557150500, 43.575898000), never the NRHP point
(-116.55709773299998, 43.57586750200005). Overture 2026-12-16.0, GERS 9cf294b7-b083-4861-8aff-c4cacb78f62b v2,
score 90.0, dist 0.0m, area 320.5m2.
footprintProblem: none. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u -42deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 4.0 m / total 10.3 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.86, 0.79, 0.64, 1], roof [0.5, 0.32, 0.24, 1], accent [0.10, 0.14, 0.18, 1], texture stucco.
Gaps: eyebrow vents/dovecotes simplified; diamond panes not modelled as bars. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (2026-12-31)

Round entrance tower reduced from 6.2 m to 4.0 m diameter (cone/finial/door/lights re-seated); forward-wing end dormer added beside existing west end dormer, two low wide eyebrow-vent dormers on the long wing, L-plan bases split so the notch stays open. Diamond panes approximated by a single horizontal bar (no diagonal cross). footprintProblem: none. Verified no-arg `sculpt.py` run (PATH=$HOME/.local/bin:$PATH, uv); `candidate.gltf` copied to `rounds/stage-5.gltf` and byte-identical (cmp), rendered for review. Wall baseColorFactor set explicitly in sculpt.py so the wall colour reads in render (not beige). JUDGE.md unchanged. Status remains held pending independent re-judge.

## Stage-6 fix (2026-12-31)

Round entrance tower made dominant and clear of the forward-wing roof: centre pushed to the street corner (drum protrudes past both wing faces, door/steps/lights re-seated on the protruding drum, cone raised), wing ridges lowered 6.2/6.0→5.6/5.5 m. Eyebrow vents rebuilt seated into the slopes (low wide bodies buried at the back, shed caps, louvered fronts, one per wing) instead of floating dormer triangles; end dormers seated at eave level. Wall baseColorFactor white (texture carries colour; no squared darkening). footprintProblem: none. Verified no-arg `sculpt.py` run (uv); `candidate.gltf` copied to `rounds/stage-6.gltf` and byte-identical (cmp), rendered at 4 azimuths and regression-checked against stage 5. Plain sash dark glazing [0.10,0.14,0.18] retained. JUDGE.md unchanged. Status remains held pending independent re-judge.

## Judge reviews

Scores: 3.5/3.0/3.0/3.5/4.0 = 3.40
Verdict: HELD
Largest discrepancy: Round entrance tower is oversized at 6.2 m diameter and end dormers, eyebrow vents and diamond-pane detail are missing
footprintProblem: none

Final scores: 3.5/3.0/3.0/3.5/4.0 = 3.40
Verdict: HELD
Largest discrepancy: Round entrance tower and its door are buried behind the forward wing roof and eyebrow dormers float as roof triangles
footprintProblem: none

Final scores: 3.5/3.0/3.0/3.5/3.5 = 3.30
Verdict: HELD
Largest discrepancy: Eyebrow vents read as near-invisible slits and diamond panes, medallion arch and stoop rails are missing
footprintProblem: none
