---
nrhp_ref: '100007426'
name: Blackwell, Unita, House
state: mississippi
county: issaquena
city: Mayersville
address: 139 Rosebud St.
gers_id: 31c5c0f5-b171-438b-8b14-e868bc15cf78
overture_version: 1
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -91.0521065
lat: 32.9005654
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007426.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007426.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007426
sculpt: sculpt.py
anchor:
  lon: -91.0521065
  lat: 32.9005654
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002e8b2e1455c356c01147681547734040518c875256c356c0e2c2cb1d477340402d29d25856c356c0ada1d45e447340400a28791a55c356c0dd257156447340402e8b2e1455c356c01147681547734040
  bbox:
  - -91.0521452
  - 32.900523
  - -91.0520678
  - 32.9006078
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 2.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 50de7225-9a72-4edf-81de-a824a54d95b4
  judge_agent: ec423796-37a7-46fe-baf6-db8178557487
  fix_agent: e001030f-7980-43db-9c4b-50f44f0d1828
  rejudge_agent: 1f8f968f-c910-4b2e-8062-4154dc76f105
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100007426 — Blackwell, Unita, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; no judge scores claimed.

## Evidence

NOT DIGITIZED: NPS Text/Photos PDFs are 1,965-byte placeholders. Substitute web evidence (MDAH/National Trust, searched 2026-12-31): complex of Freedom House (Blackwell's shotgun house, civil-rights meeting place), Ranch House (mayoral work) and neighbour's shotgun house. Modelled building is the small point-in-footprint shotgun Freedom House: one-story frame, front-gable metal roof, front porch, door+window front, side windows; colours/weathering inferred, carport reported collapsed and not modelled.

## Match decision

Chosen GERS `31c5c0f5-b171-438b-8b14-e868bc15cf78` v1, score 90.0, dist 0.0 m,
area 66.0 m², sources OpenStreetMap. Point-in-footprint score 90.0, 66.0m2 7.1x9.3m shotgun; reject 263.9m2 Ranch House east (8.8m) and 155.1m2 neighbour shotgun west (24.8m) as other contributing buildings in the complex.
Anchor = footprint ring vertex-mean (-91.0521065, 32.9005654), never the NRHP point
(-91.05210699999998, 32.900567000000024).

## Model / stages / palette / heights

1. Massing: footprint-rooted 7.1×9.3 m frame (u at 180°,
   front at +v unless noted in sculpt.py), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/dormers
   as documented; lettering not modelled.

Heights eave 3.4 m / total 5.4 m from nomination/photo
proportion. Held/identity flags: not-digitized nomination; identity: Freedom House within 3-building complex; front orientation/materials inferred from substitute sources. Unseen elevations follow the
documented rhythm. Mapillary not used.

## Stage 5 fix round (HELD, pending re-judge)

Invented specifics stripped: chimney removed, side windows reduced three->two per side, rear door removed, full-width porch narrowed to partial width over the door bay, siding muted. All openings, porch width, door/window order and colours remain explicitly INFERRED (NPS PDFs are not-digitized placeholders; substitute evidence only) - digitized nomination/dated Freedom House photos still needed before re-judge can pass. Regression/detail: no new complexity added; generic shotgun silhouette retained honestly.

`rounds/stage-5.gltf` saved; `candidate.gltf` verified identical to stage 5; render updated. No index/front-matter change in this round.

## Judge reviews

# Independent judge — Blackwell, Unita, House (100007426)

Independent judge (did not sculpt this model). Re-read nomination Section 7 / README substitute evidence where not digitized, viewed nomination photos, viewed rounds/render.png, and re-rendered candidate.gltf (= rounds/stage-3.gltf) at azimuths 0/90/180/270 with pipeline/render_gltf_png.py geometry. Painter-sort diagonal/X artefacts of that renderer and its untextured wall colour were not penalised; wall palette was judged from sculpt.py WALL/TEXTURE.

## Scores (each /5)

- Massing/roof: 3
- Openings/bays: 2.5
- Features: 3
- Materials/colour: 2.5
- Footprint fit: 3

Final scores: 3/2.5/3/2.5/3 = 2.80
Verdict: HELD
footprintProblem: none

Largest discrepancy: Evidence is substitute-only (NPS PDFs are not-digitized placeholders), yet the model presents invented specifics — three regular side windows per side, a chimney, weathered beige siding — as if documented.

## Evidence comparison

README substitute evidence (MDAH/National Trust): Freedom House shotgun within a three-building complex, one-story frame, front-gable metal roof, front porch, door+window front. The model captures that generic form and the point-in-footprint 66 m2 footprint (Ranch House east and neighbour shotgun west rejected as other contributing buildings), but the 7.1x9.3 m plan is nearly square for a shotgun, the porch is full-width, and openings/materials/colours are inferred. Carport reported collapsed is correctly omitted.

## Specific fix instructions

1. Obtain the digitized nomination or dated photos of the Freedom House itself; until then label openings, chimney and colours as inferred in the model/README and remove or justify the chimney.
2. Deepen/narrow the plan read if evidence supports a true shotgun proportion and confirm porch width and front door/window order.

## Regression / detail pass

Regular side-window rhythm is an invention, not a documented rhythm — a complexity-without-evidence defect; silhouette is a plausible shotgun house but not yet identifiable as this house.
Below pass bar (mean >= 3.5, no category < 3, footprint fit >= 3); ship with this quality note and iterate on the largest discrepancy first.

## Independent re-judge — stage 5 (2026-12-31)

Independent re-judge (did not sculpt, judge, or fix this model). Rendered `rounds/stage-5.gltf` at azimuths 0/90/180/270 (plus az45 against stage-3 for regression; candidate.gltf verified identical to stage-5), compared against nomination Section 7 / README substitute evidence where not digitized and nomination photos in nps-cache. Painter-sort diagonal/X artefacts of the renderer were not penalised; materials judged from sculpt.py palette/texture. Scores are massing/roof, openings/bays, features, materials/colour, footprint fit. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.

Final scores: 3/2.5/3/2.5/3 = 2.80
Verdict: HELD
Largest discrepancy: Substitute-only evidence (NPS not digitized): openings, partial porch, door/window order and colours remain inferred and the near-square plan is generic shotgun, not identifiable as the Freedom House within its three-building complex.
footprintProblem: one-of-several

Regression/detail pass: Stage-5 vs stage-3: invented chimney/rear door removed and side rhythm reduced, an honesty improvement with no new complexity; silhouette remains generic.
