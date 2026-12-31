---
nrhp_ref: '86000738'
name: Morgan High School Mechanical Arts Building
state: utah
county: morgan
city: Morgan
address: 20 N. One Hundred E
gers_id: c3dab170-82a8-4df8-86e4-6e3967dd9856
overture_version: 2
status: finished
held_reason: null
lon: -111.676087575
lat: 41.036845425
eave_height_m: 5.0
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000738.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000738.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000738
anchor:
  lon: -111.676087575
  lat: 41.036845425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000ac39403047eb5bc05191f936b3844440fcebcb8841eb5bc0def7b9ebb68444401f042ed942eb5bc0be70427cbb84444099b10d8148eb5bc0c6c958c8b7844440ac39403047eb5bc05191f936b3844440
  bbox:
  - -111.6763003
  - 41.0367192
  - -111.6758749
  - 41.0369716
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: 4db575ac-72b4-4122-8494-ece9b501b9cc
  judge_agent: 3ce1d090-5912-43c7-a62d-9062ae5187c6
  fix_agent: 5ea022d2-950c-47c7-912f-3b7d937a6363
  rejudge_agent: 4806bbdd-5b9c-4c6d-8576-eda7abeefdc9
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000738 — Morgan High School Mechanical Arts Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, pending judge).

## Evidence

Morgan High School Mechanical Arts Building (1936), one-story Art Deco brick, gable roof with surrounding parapet, rectangular plan, projecting entrance vestibule on narrow east end, two doors north side, doorway + garage entrance west end, walls in vertical panels by low-relief pilasters with stylized geometric concrete capitals projecting through coping (crenelated). Photo 1 viewed.

## Match decision

Top candidate c3dab170 score 90, point-in-footprint, 531 m2 rotated rectangle 31.6x16.9 m; 8214 m2 campus complex 15.8 m away rejected as merged school complex. Accepted.
Anchor = footprint ring vertex-mean (-111.676087575, 41.036845425),
never the NRHP point [-111.67602055799995, 41.03683625800005]. Footprint 530.6 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure records not sculpted).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 5.0 m, total 7.2 m. Eave 5.0 m / total 7.2 m from nomination description + photo proportion; Overture height 4.902390480041504 not used as eave.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix round (2026-12-30, HELD model)

Brick with concrete capitals/coping; gable lowered and inset behind a raised parapet so the silhouette is parapet-led; regular tall narrow windows paired in each pilaster panel on both long elevations, north doors replacing window pairs in their panels (no overlap); east entrance vestibule projects further with flat coping cap and side lights; west garage entrance + doorway at documented scale.

Common to all UT-1 stage-5 fixes: dark-glass accent material (window/door fill was pale trim-coloured), wall colour now carried as baseColorFactor over a near-white wall texture so it reads with or without texture sampling (stage-3 walls rendered uniform pale beige in the painter renderer), and <=2.2 m panelization of walls/openings/gable planes so single-quad planes no longer mis-sort over openings. Openings kept as regular rectangles/arches in documented bay rhythm; no floating features; flat roofs flat. Rendered with pipeline/render_gltf_png.py and viewed against the nomination photos/text in the UT-1 cache. Quality/front matter unchanged pending independent re-judge.

`rounds/stage-5.gltf` = candidate built by the committed clean `sculpt.py`.

## Judge reviews

# Independent judge — Morgan High School Mechanical Arts Building (86000738)

Judge: independent judge (did not sculpt this model), Utah tranche UT-1, 2026-12-30.
Method: rendered `candidate.gltf` with `pipeline/render_gltf_png.py` and compared
against nomination photos and Section 7 text in the UT-1 evidence cache, plus
the building README/match record. Scores are massing/openings/features/
materials/footprint-fit, each /5. Pass bar: mean >= 3.5, none < 3, footprint >= 3.

- Massing/roof: 3/5
- Openings/bays: 2/5
- Features: 3/5
- Materials/color: 2/5
- Footprint fit: 4/5

Final scores: 3/2/3/2/4 = 2.80
Verdict: HELD
Largest discrepancy: Long parapeted rectangle and pilaster/crenellation rhythm are present, but pale walls, a fully exposed dark gable roof and sparse oversized X windows contradict the brick Art Deco photo with many tall narrow panel windows and parapet-hidden roof.
footprintProblem: none

## Fix instructions

Recolour brick with concrete capitals/coping; lower/hide the gable behind the surrounding parapet so the silhouette is parapet-led; add regular tall narrow windows in each pilaster panel on the long elevations; make the east entrance vestibule project legibly and add north doors/west doorway+garage entrance at documented scale.

Regression/detail note: do not add irregular or X-braced window geometry as
detail; openings must stay regular rectangles/arches in a documented bay
rhythm, and silhouette features (towers, caps, dormers, chimneys, parapets)
must match the nomination photos, not generic substitutes.

## Re-judge (independent, stage-5, 2026-12-30)

Re-judge: independent agent (did not sculpt/fix/judge these models). Method: rendered candidate.gltf (= rounds/stage-5.gltf, verified identical) and stage-3 with pipeline/render_gltf_png.py; compared against cache-ut1 nomination photos/text, README and prior JUDGE.md. Scores massing/openings/features/materials/footprint-fit; bar mean>=3.5, none<3, footprint>=3.

Re-judge scores: 4/4/4/4/4 = 4.00
Verdict: PASS
Largest discrepancy: Brick parapet-led long block with pilaster panels, tall narrow paired windows and projecting east vestibule matches photo; gable still visible inside parapet and a pale shard shows on roof plane.
footprintProblem: none
Regression check: Improved vs stage-3 (brick, parapet raised, regular panel windows, no X windows); no regression.
