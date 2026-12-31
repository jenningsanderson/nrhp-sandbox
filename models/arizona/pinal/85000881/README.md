---
nrhp_ref: '85000881'
name: Casa Grande Hotel
state: arizona
county: pinal
city: Casa Grande
address: 201 W. Main Ave.
gers_id: 5031791f-bbd6-4f3c-b11a-f4df9a530be1
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.75633505
lat: 32.87572995
eave_height_m: 4.1
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000881.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000881.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000881
sculpt: sculpt.py
anchor:
  lon: -111.75633505
  lat: 32.87572995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000003c54ae4b68f05bc03c44488215704040d1a3f32b67f05bc06725523f14704040555dd1f764f05bc088a1d5c919704040245a97bf67f05bc003136ee81c704040357a354069f05bc041f50f2219704040adb0cf5268f05bc05ffa4d1718704040c465cba868f05bc05fe6e03e17704040e9e225ee67f05bc09b8e006e167040403c54ae4b68f05bc03c44488215704040
  bbox:
  - -111.756424
  - 32.8756179
  - -111.7561626
  - 32.8758822
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000881 — Casa Grande Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (nomination text read; Photos PDF viewed, cache-az4-1)

Casa Grande/Gould Hotel: originally single-storey double-bay adobe commercial, stuccoed arcade with arches (brackets made into arches) and north/east walls, exposed adobe west, red-tile roof over arcade replacing sleeping porch, low-pitched metal gable main roof concealed east/north by red-tile-trimmed parapet, two-storey cast-concrete stucco addition south end medium gable, eight double-hung windows east facade.

## Match decision

Chosen GERS `5031791f-bbd6-4f3c-b11a-f4df9a530be1` v4, score 39.0, dist 1.0 m,
area 364.7 m², sources Microsoft ML Buildings. score 39.0 at 1.0m margin 11.8; irregular 365m2 footprint modelled as long arcade block + south two-storey addition.
Anchor = footprint ring vertex-mean (-111.75633505, 32.87572995), never the NRHP point
(-111.75643281599997, 32.87576164400008).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled rect (fractions (0.02, 0.98, 0.02, 0.98) of footprint extents
   (-8.35, 14.23, -9.86, 9.19) m, u at 56.1°), roof form per nomination — cross/hip/gable/flat as documented, not collapsed.
2. Openings/features: bay rhythm, doors/windows on modelled walls only (never footprint bbox),
   porches attached to modelled walls where documented.
3. Refinement: documented chimneys/dormers only, bands/parapets/vigas/buttresses/cupola/belfry
   as evidenced; lettering not modelled.

5. Fix round (stage-5, judge HELD): red-tile roof removed from main/south blocks: low metal (dark accent) gable concealed by parapet with red-tile trim band, tile only over arcade shed; east facade eight regular windows on modelled wall, seven arcade arches with piers, exposed adobe west wall panel with arched openings; total corrected to 8.0 m south addition.

Palette WALL [0.9, 0.85, 0.75, 1] texture `stucco` (documented material), ROOF [0.64, 0.31, 0.21, 1],
ACCENT [0.3, 0.24, 0.2, 1]. Heights eave 4.1 m / total 8.0 m from nomination
storeys/ceilings and photo proportion. Gaps/inference flagged in held_reason/match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 85000881 (Pinal, Arizona)

Independent judge (did not sculpt); candidate.gltf render compared with nomination text/photos in cache-az4-1.

Scores: 3/3/3/2.5/3 = 2.90
Verdict: HELD
Largest discrepancy: red-tile roof is spread over whole main block and south addition, whereas evidence is low metal gable concealed by red-tile-trimmed parapet with tile only over arcade
footprintProblem: complex

Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Long stucco arcade block with arched openings/piers and taller south two-storey addition are recognisable, but east facade has five windows not eight, arcade arches are sparse, exposed adobe west wall and sleeping-porch history are not differentiated. Text PDF not digitized in cache; judged from Photos/inventory + photos.

## Regression / detail check
Regression/detail: openings regular but under-counted on east; roof material/silhouette is main regression, parapet trim band token.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix); candidate.gltf (=stage-5) render compared with stage-3 render and nomination text/photos in cache-az4-1. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: irregular 365 m2 footprint modelled as long rectangle; arcade/east facade on far faces, south two-storey addition weakly differentiated in render
footprintProblem: complex

### Critique
Red tile removed from main/south blocks: low dark metal gable concealed by parapet with red-tile trim band, tile only over arcade shed; eight east windows, seven arcade arches/piers, exposed adobe west panel with arched openings. Text PDF not digitized; judged from Photos/inventory evidence in cache.

### Regression / detail check
vs stage-3: roof material/silhouette regression corrected, east window count 5->8 and arcade density fixed, openings regular.

## Re-judge after stage-5 fix (separate critical judge, not sculptor)

Candidate render (= rounds/stage-5.gltf, byte-identical) compared with nomination Section 7/photos in cache-az4-1 and with stage-3 render for regression. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
Verdict: HELD
Largest discrepancy: complex main-block/south-addition footprint; dark low metal roof plane still dominates and south two-storey addition merges into main block read
footprintProblem: complex

Red tile correctly removed from main/south blocks: low dark metal gable concealed by parapet with red-tile trim band, tile only over arcade shed, east facade eight regular windows, seven arcade arches with piers, exposed adobe west panel with arched openings. This matches the inventory/photos evidence (text PDF not digitized in cache).

Regression/detail: east openings now regular and correctly counted in geometry, arcade arches legible, no invented chimney/dormer; roof material/silhouette error from stage-3 is fixed, though the dark roof plane is visually heavy.
