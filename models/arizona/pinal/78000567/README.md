---
nrhp_ref: '78000567'
name: Casa Grande Stone Church
state: arizona
county: pinal
city: Casa Grande
address: Florence Blvd. and N. Park Ave.
gers_id: 72d5674a-ab02-468b-aac3-30c9c1bb3649
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.75438346
lat: 32.87986129
eave_height_m: 5.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000567.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000567.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000567
sculpt: sculpt.py
anchor:
  lon: -111.75438346
  lat: 32.87986129
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000b2e20ade46f05bc026cc0fb79e704040a6c123e046f05bc0882ea86f99704040dd0e684444f05bc034304d6c997040402af1ca3f44f05bc005590520a4704040c8e41e5c4bf05bc06b943f29a47040402704615d4bf05bc031b610e4a07040403aeeefc748f05bc072778ce1a0704040cfadc6c848f05bc0e40a94b99e704040b2e20ade46f05bc026cc0fb79e704040
  bbox:
  - -111.7545999
  - 32.8796821
  - -111.7541656
  - 32.8800098
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000567 — Casa Grande Stone Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (nomination text read; Photos PDF viewed, cache-az4-1)

1927 rectangular one-storey local fieldstone church ~70x40ft, raised basement, gabled red-tile roof, SW cement porch stone arches + projecting 24ft vestibule, stepped gables at right angles to main roof, octagonal belfry copper dome over vestibule, stone buttresses east/west with 3/1 windows flat arches, south curved parapet + belled-arch stained glass, 15ft sanctuary ceiling; joined 1952 Sunday School L wing not modelled.

## Match decision

Chosen GERS `72d5674a-ab02-468b-aac3-30c9c1bb3649` v2, score 90.0, dist 0.0 m,
area 900.2 m², sources OpenStreetMap, Microsoft ML Buildings. point-in-footprint score 90 but 900m2 L footprint merges church + Sunday School; church modelled in east leg/south portion only; identity_held merged.
Anchor = footprint ring vertex-mean (-111.75438346, 32.87986129), never the NRHP point
(-111.75432982099994, 32.87987870000006).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled rect (fractions (0.6, 0.99, 0.37, 0.99) of footprint extents
   (-20.32, 20.26, -16.36, 19.75) m, u at 179.8°), roof form per nomination — cross/hip/gable/flat as documented, not collapsed.
2. Openings/features: bay rhythm, doors/windows on modelled walls only (never footprint bbox),
   porches attached to modelled walls where documented.
3. Refinement: documented chimneys/dormers only, bands/parapets/vigas/buttresses/cupola/belfry
   as evidenced; lettering not modelled.

5. Fix round (stage-5, judge HELD): vestibule and belfry pulled inside modelled rect (no protrusion beyond footprint portion), heights capped at stated 9.2 m total (nave ridge 8.0, dome 9.05), stepped front/vestibule gable parapets, curved-parapet arc segments, tapered buttresses, dome in pale trim for copper patina instead of red tile; merged Sunday-School footprint unchanged.

Palette WALL [0.58, 0.5, 0.42, 1] texture `stone` (documented material), ROOF [0.62, 0.3, 0.2, 1],
ACCENT [0.35, 0.45, 0.55, 1]. Heights eave 5.6 m / total 9.2 m from nomination
storeys/ceilings and photo proportion. Gaps/inference flagged in held_reason/match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 78000567 (Pinal, Arizona)

Independent judge (did not sculpt); candidate.gltf render compared with nomination text/photos in cache-az4-1.

Scores: 3/3/3/3.5/2.5 = 3.00
Verdict: HELD
Largest discrepancy: 900 m2 L footprint merges church with 1952 Sunday School wing; modelled church portion/vestibule protrudes beyond footprint and belfry rises to 11.5 m vs stated 9.2 m total
footprintProblem: merged

Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Fieldstone nave, red-tile gable, buttresses, tall side windows, arched front window and octagonal belfry are recognisable. Stepped gables and curved south parapet are missing/flat-boxed; belfry cone is red tile rather than copper dome; vestibule porch arches are simplified.

## Regression / detail check
Regression/detail: side windows regular; belfry silhouette present but cap material/height wrong; buttresses crude slabs.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix); candidate.gltf (=stage-5) render compared with stage-3 render and nomination text/photos in cache-az4-1. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: 900 m2 L footprint merges church with 1952 Sunday School wing; only church portion modelled
footprintProblem: merged

### Critique
Vestibule/belfry pulled inside modelled rect, heights capped at stated 9.2 m (dome pale copper-patina, not red tile), stepped gable parapets, curved-parapet arc segments and tapered buttresses added; fieldstone/red-tile/arched openings match. Arc stepping is crude.

### Regression / detail check
vs stage-3: belfry height/material corrected, side windows regular, buttresses improved from slabs; no protrusion beyond footprint portion.

## Re-judge after stage-5 fix (separate critical judge, not sculptor)

Candidate render (= rounds/stage-5.gltf, byte-identical) compared with nomination Section 7/photos in cache-az4-1 and with stage-3 render for regression. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: 900 m2 L footprint merges church with 1952 Sunday School wing; modelled church portion only
footprintProblem: merged

Vestibule/belfry pulled inside the modelled rect, total height capped at stated 9.2 m, stepped gable parapets and curved-parapet arc segments added, buttresses tapered, and belfry dome is now pale copper-patina trim instead of red tile, per Section 7 (fieldstone nave, red-tile gable, octagonal belfry with copper dome, stepped gables). Side windows remain sparse in render and parapet arcs read as horizontal slats.

Regression/detail: no protrusion beyond footprint portion and height/material errors fixed; openings regular where present, no invented chimney/dormer. Slat-like stepped parapet is over-complex but evidenced in intent.
