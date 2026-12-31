---
nrhp_ref: '16000616'
name: Hermitage, The
state: mississippi
county: pearl_river
city: Picayune
address: 1 River Rd.
gers_id: 5d9ae317-2aa9-4f7a-939b-a02710a212cb
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
lon: -89.6931011
lat: 30.5427429
eave_height_m: 4.4
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000616.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000616.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000616
sculpt: sculpt.py
anchor:
  lon: -89.6931011
  lat: 30.5427429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000ae2358665b6c56c09306126ff88a3e40d5f2b9c95e6c56c00ed4ced5fb8a3e40b7d672c25f6c56c061116855f08a3e4071ba1bfa5d6c56c0f175638bee8a3e4065822bea5d6c56c0a995534cef8a3e40d740a9ac5c6c56c0bc348f0dee8a3e40d69ccdf45c6c56c08e603eb4ea8a3e40613024cc596c56c0c5f53988e78a3e40a99a6a77596c56c0c9022670eb8a3e40786cba545b6c56c05713fa4fed8a3e40e3f49ac35a6c56c0b3bb9b02f48a3e40c7b6b17e586c56c00ddfc2baf18a3e40eba6391e586c56c0e7244a31f68a3e40256e5f515b6c56c0d4090d69f98a3e40ae2358665b6c56c09306126ff88a3e40
  bbox:
  - -89.6933447
  - 30.5425954
  - -89.6928783
  - 30.5429052
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 50de7225-9a72-4edf-81de-a824a54d95b4
  judge_agent: ec423796-37a7-46fe-baf6-db8178557487
  fix_agent: e001030f-7980-43db-9c4b-50f44f0d1828
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 16000616 — Hermitage, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

One-story Colonial Revival estate house, U-plan: 1858 hipped-slate-roof west block with full-width undercut gallery on eight square Tuscan posts, five bays of 6/9 shuttered windows; 1917 east wings forming courtyard with octagonal rooms/conical slate bay roofs at junctions; clapboard walls, brick foundation, wide cornice, pedimented courtyard gallery, brick chimney. Section 7 + embedded exterior Photos 1-4 viewed (Photos PDF placeholder). Pool house/gate/cemetery excluded.

## Match decision

Chosen GERS `5d9ae317-2aa9-4f7a-939b-a02710a212cb` v4, score 45.4, dist 24.6 m,
area 756.8 m², sources Microsoft ML Buildings. Score 45.4 dist 24.6m polygon-overlap 1.00, margin 43.0; 756.8m2 U-shaped footprint matches house+ wings. NRHP point is in courtyard/garden south of footprint, hence distance.
Anchor = footprint ring vertex-mean (-89.6931011, 30.5427429), never the NRHP point
(-89.69307684089306, 30.542389081465426).

## Model / stages / palette / heights

1. Massing: footprint-rooted 44×34 m frame (u at 0°,
   front at +v unless noted in sculpt.py), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 4.4 m / total 7.0 m from nomination/photo
proportion. Held/identity flags: complex U-plan simplified; contributing pool house/gate excluded. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Wings shortened/thickened to compact U (west block 11x26 m, wings 24x8 m; extents ~38x27 m vs 44x34 m); octagonal junction rooms moved to the wing/west-block junctions with conical slate roofs, finials and outward bay windows; west gallery rebuilt as undercut continuation of the hip roof on eight square Tuscan posts; pedimented courtyard gallery on two columns added; wing windows set to documented counts (courtyard 3+3, east ends 2+2, north outer 3, south outer 4); brick foundation and chimney in accent. Regression/detail: five-bay shuttered west front retained.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — The Hermitage (16000616)

Independent judge (did not sculpt this model). Re-read nomination Section 7 / README substitute evidence where not digitized, viewed nomination photos, viewed rounds/render.png, and re-rendered candidate.gltf (= rounds/stage-3.gltf) at azimuths 0/90/180/270 with pipeline/render_gltf_png.py geometry. Painter-sort diagonal/X artefacts of that renderer and its untextured wall colour were not penalised; wall palette was judged from sculpt.py WALL/TEXTURE.

## Scores (each /5)

- Massing/roof: 2.5
- Openings/bays: 2.5
- Features: 2.5
- Materials/colour: 3.5
- Footprint fit: 3

Final scores: 2.5/2.5/2.5/3.5/3 = 2.80
Verdict: HELD
footprintProblem: none

Largest discrepancy: The U-plan wings are overlong thin bars (44x34 m extents) and the octagonal junction rooms protrude outside the north/south faces instead of sitting at the courtyard junctions with conical slate bay roofs.

## Evidence comparison

Section 7 and exterior Photos 1-4: one-story Colonial Revival U-plan house; 1858 hipped-slate west block with full-width undercut gallery on eight square Tuscan posts and five bays of 6/9 shuttered windows; 1917 east wings forming a courtyard with octagonal rooms at the junctions; clapboard, brick foundation, wide cornice, pedimented courtyard gallery. Five west bays, shutters and gallery posts are present, but the gallery roof is a flat slab rather than the undercut hip continuation, the courtyard pedimented gallery is absent, wing windows are sparse invented rhythm, and chimneys/foundation are token. White clapboard/slate palette is right; the U footprint itself matches (NRHP point in the courtyard), so footprint fit is borderline-pass despite model overfill.

## Specific fix instructions

1. Shorten/thicken the wings to photo proportions and move the octagonal bays to the courtyard junctions with conical roofs.
2. Rebuild the west gallery as an undercut continuation of the hip roof on square Tuscan posts and add the pedimented courtyard gallery; evidence the wing bay counts.

## Regression / detail pass

West-front rhythm is regular and documented, wing rhythm is invented; silhouette reads as a U of bars, not the compact estate house in the photos.
Below pass bar (mean >= 3.5, no category < 3, footprint fit >= 3); ship with this quality note and iterate on the largest discrepancy first.

## Independent re-judge — stage 5 (2026-12-31)

Independent re-judge (did not sculpt, judge, or fix this model). Rendered `rounds/stage-5.gltf` at azimuths 0/90/180/270 (plus az45 against stage-3 for regression; candidate.gltf verified identical to stage-5), compared against nomination Section 7 / README substitute evidence where not digitized and nomination photos in nps-cache. Painter-sort diagonal/X artefacts of the renderer were not penalised; materials judged from sculpt.py palette/texture. Scores are massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/3/3/3.5/3 = 3.10
Verdict: HELD
Largest discrepancy: U wings remain roof-dominated bars and octagonal junction rooms/conical roofs are not legible at the courtyard junctions, though the compact U, undercut west gallery and pedimented courtyard gallery now read.
footprintProblem: none

Regression/detail pass: Stage-5 vs stage-3: wing counts documented and gallery rebuilt undercut; five-bay shuttered west front retained, no invented ornament added.
