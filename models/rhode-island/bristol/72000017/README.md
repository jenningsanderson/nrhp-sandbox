---
nrhp_ref: '72000017'
name: Reynolds, Joseph, House
state: rhode-island
county: Bristol
city: Bristol
address: 956 Hope St.
gers_id: 30a3118f-5074-4b59-8938-53a309d636a6
overture_version: 2
status: finished
lon: -71.2784765
lat: 41.683442166666666
eave_height_m: 8.8
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/72000017.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/72000017.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/72000017
sculpt: sculpt.py
anchor:
  lon: -71.2784765
  lat: 41.683442166666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000e063b0e2d4d151c08baa5fe97cd74440873254c5d4d151c03fa9f6e978d74440185b0872d0d151c09203763579d74440d1949d7ed0d151c0c710001c7bd744404d689258d2d151c0862172fa7ad74440ee5f5969d2d151c09c1551137dd74440e063b0e2d4d151c08baa5fe97cd74440
  bbox:
  - -71.2786185
  - 41.6833775
  - -71.2783475
  - 41.6835045
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 13ca682f-2f7f-499a-9dd0-4a0ed951681c
  judge_agent: 78e283ea-5b69-4154-a0d5-c243c948fae3
  fix_agent: 103dad3d-b0a3-4285-8cda-c29fdcf95a25
  rejudge_agent: fd7ab70b-7c42-40c8-bd78-ea248aa1648b
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 72000017 — Reynolds, Joseph, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (Section 7 read; nomination photos viewed)

- Begun 1698 Joseph Reynolds; timber/clapboard, five bays wide, stone foundation, centre-hall four-room plan, two interior chimneys.
- Salt-box silhouette: gable roof above three full storeys at front (west), sloping down to less than two storeys at rear; projecting eaves cornice above plaster cove across front.
- Wooden two-storey ell extends from rear, later brick extension to ell; pedimented fanlighted front door, enlarged 6/6 sash windows.
- Photo p.3 entrance (west) front 1971: five bays, tall second-floor windows, smaller third-floor windows, central pedimented door, two chimneys behind ridge, dark clapboard.

## Match decision

Chosen 30a3118f score 69.4 dist 0.6m polygon-overlap 1.00 area 227.8m2, main block plus rear ell outline. Rejected 4bd258f9 (16.8, 23.2m, 556.7m2 north) and 5f04f9e8/49657197/08598628 as neighbours. Identity confident. Anchor = footprint ring vertex-mean (-71.2784765, 41.683442166666666),
never the NRHP point (-71.27845684842025, 41.683450628889396).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Front eave 8.8m (three full storeys), ridge 9.6m, rear saltbox eave about 5.0m, chimneys 10.8m; Overture height 5.89m is a rear/ML average, rejected for front.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering is not modelled.

## Stage-5 fix round (judge HELD, 3.20)

Addressed largest discrepancy first: dark clapboard now renders dark
brown/grey (light clapboard texture + wall baseColorFactor; previously
texture-only wall fell back to pale beige), and side upper windows that
collided with the salt-box slope were removed — side elevations now have
upper windows only at front/mid bays where the roof clears them plus one
lower rear window, replacing the invented uniform grid. Brick ell toned to
muted brick and limited to the far extension portion (u>7.8 m); wooden ell
keeps two bays/side, brick part one lower bay/side; invented east-end door
removed. Fanlight added in the pedimented door surround, stepped plaster
cove under a projecting front cornice, stone-grey foundation band,
chimneys raised to project clear of the ridge (11.3 m), front roof slope
steepened (ridge 10.1 m) while keeping the long salt-box rear slope.
Regression check vs stage-3: regular five-bay front rhythm kept, no
dormers/finials/signage invented, two chimneys. Unimplemented: none of the
judge's concrete items; side/ell bay positions remain inference (no side
photo in the nomination set). Verified `uv run python sculpt.py` exit 0,
`rounds/stage-5.gltf` = candidate, rendered and compared with stage-3 and
the 1971 entrance-front photo. Front-matter quality/status untouched
(SPEC total height in sculpt.py updated to 11.3 m for the raised chimneys).

## Judge reviews

# Judge — 72000017 Reynolds, Joseph, House (independent, did not sculpt)
Final scores: 3.5/3/3/2.5/4 = 3.20
Verdict: HELD
Largest discrepancy: Dark clapboard main house renders pale beige and side upper windows collide with the salt-box roof slope, breaking the documented silhouette/openings.
footprintProblem: none

## Per-category justification
- Massing/roof 3.5: Salt-box profile (three-storey front, long rear slope to <2 storeys), rear ell and brick extension are recognisable; front roof slope is very shallow (8.8->9.6 m) and ell roof/massing is bulky, gable-end triangles read oddly in render.
- Openings/bays 3: Front five bays x three floors with smaller third-floor windows and centre door matches photo, regular rhythm; side elevations get an invented uniform 4-bay x 2-floor grid whose rear upper windows intersect/are clipped by the salt-box slope, ell windows uniform/invented, east-end door not evidenced.
- Features 3: Pedimented door hood, steps, projecting front cornice band, two interior chimneys behind ridge, stone foundation band; fanlight not legible, plaster cove absent, chimneys barely project in render.
- Materials/color 2.5: Photo/text dark clapboard renders pale beige; brick ell extension is an oversaturated brown slab dominating the rear, foundation is a brown band rather than stone.
- Footprint fit 4: Confident match (score 69.4, 0.6 m, overlap 1.00), main+ell outline and span fit bbox; no footprint problem.

## Identity / regression-detail
Identity confident, not assumptive/partial. Regression/detail: regular front rhythm good, but uniform side grid is complexity without evidence and creates roof-window collisions; chimneys correct count/position, no dormers/finials/signage invented (correct).

## Concrete fix instructions
1. Darken clapboard material so rendered GLTF reads dark brown/grey clapboard; tone brick ell to muted brick and limit it to the documented extension portion.
2. Remove/reposition side upper windows that hit the salt-box slope; base side/ell openings on evidence or reduce to fewer, lower rear openings.
3. Raise chimney projection/visibility behind ridge, add fanlight in pedimented door surround and plaster cove under front cornice.
4. Check front roof pitch against photo (steeper front slope) without losing salt-box rear slope.

## Re-judge stage-5 (independent, did not sculpt or fix)
Re-judge scores: 4/3.5/3.5/3.5/4 = 3.70
Verdict: PASS
Largest discrepancy: Model is now very dark overall — dark clapboard, roof and chimneys merge in render, so fanlight/cove/chimney projection are present in geometry but barely legible; side/ell bay positions remain inference (no side photo).
footprintProblem: none

Justification: Massing 4 — salt-box profile with steepened front slope, long rear slope, rear ell and brick extension recognisable and closer to the 1971 front photo. Openings 3.5 — regular five-bay front over three floors with smaller third-floor windows and centre door; side upper windows no longer collide with the salt-box slope, invented uniform grid and east-end door removed. Features 3.5 — pedimented door hood with fanlight, stepped plaster cove under projecting cornice, stone foundation, two chimneys raised clear of ridge; legibility low in render. Materials 3.5 — dark brown/grey clapboard now renders dark as documented, brick limited to the far ell extension and muted, foundation stone-grey; ell brick still a saturated patch. Footprint 4 — confident match, main+ell outline and span fit.
Prior discrepancy fixed? Yes — dark clapboard and roof/window collisions, the two named defects, are both corrected; fanlight, cove, chimney and front-pitch items done.
Regressions vs stage-3: No geometry regression; reduced side/ell openings are evidence-based simplification. Only legibility regression is overall darkness merging roof/walls/chimneys. Candidate verified identical to rounds/stage-5.gltf; rendered rejudge-render.png and compared with stage-3 and the entrance-front photo.
