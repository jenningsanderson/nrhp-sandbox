---
nrhp_ref: '02000754'
name: Kilcrease, V.W., Building
state: arizona
county: pinal
city: Casa Grande
address: 139 W. First St.
gers_id: d2f1e262-8437-4805-aa09-5da2ff3bd020
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.7551524
lat: 32.87668535
eave_height_m: 7.0
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000754.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000754.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000754
sculpt: sculpt.py
anchor:
  lon: -111.7551524
  lat: 32.87668535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000be0c6bcf51f05bc0307777ae397040409972cf0454f05bc046f58c333c704040bcb20b0657f05bc0afaa03c534704040e14ca7d054f05bc0992cee3f32704040be0c6bcf51f05bc0307777ae39704040
  bbox:
  - -111.7553115
  - 32.8765335
  - -111.7549933
  - 32.8768372
publishable: false
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000754 — Kilcrease, V.W., Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, fix round).
Status held: stage-5 fix addressing judge's largest discrepancy; awaiting re-judge.

## Evidence (nomination text read; Photos PDF viewed, cache-az4-1)

Two-storey Commercial Style rusticated concrete block; first storey full lot depth, second only front half; flat roof, parapets, stepped side parapets; large single-light storefront windows, two adjacent central entry doors with transoms plus offset hardboard door, second-floor steel casements with recessed triangular pediments; no porch/canopy.

## Match decision

Chosen GERS `d2f1e262-8437-4805-aa09-5da2ff3bd020` v1, score 90.0, dist 0.0 m,
area 461.7 m², sources OpenStreetMap, USGS Lidar. point-in-footprint score 90; rotated rectangle fits full-frontage commercial block.
Anchor = footprint ring vertex-mean (-111.75515240, 32.87668535), never the NRHP point
(-111.75515779299997, 32.87667141800006).

## Model / stages / palette / heights

1. Massing: footprint-rooted modelled rect (fractions (0.01, 0.99, 0.01, 0.99) of footprint extents
   (-15.24, 15.24, -7.6, 7.6) m, u at -124.4°), roof form per nomination — cross/hip/gable/flat as documented, not collapsed.
2. Openings/features: bay rhythm, doors/windows on modelled walls only (never footprint bbox),
   porches attached to modelled walls where documented.
3. Refinement: documented chimneys/dormers only, bands/parapets/vigas/buttresses/cupola/belfry
   as evidenced; lettering not modelled.

5. Fix round (stage-5, judge HELD): triangular pediments replace rectangular trim, three-step side parapets + front parapet cap, storefront/door transoms; documented 100x100 ft lot depth not modelled beyond the 30x15 m footprint (overshoot would worsen footprint fit), first storey full footprint depth / second front half retained.

Palette WALL [0.63, 0.56, 0.48, 1] texture `ashlar` (documented material), ROOF [0.25, 0.24, 0.23, 1],
ACCENT [0.16, 0.2, 0.24, 1]. Heights eave 7.0 m / total 7.4 m from nomination
storeys/ceilings and photo proportion. Gaps/inference flagged in held_reason/match decision;
unseen elevations follow documented rhythm. Mapillary not used — NPS text/photos sufficient.

## Judge reviews

# Judge — 02000754 (Pinal, Arizona)

Independent judge (did not sculpt); candidate.gltf render compared with nomination text/photos in cache-az4-1.

Scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: footprint/model is ~30x15 m (462 m2) against nomination 100x100 ft lot with first storey using full lot extent; building reads half-depth
footprintProblem: too-small

Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Two-storey front-half massing, flat parapet roof, central paired doors, offset door, large storefront panes and six upper casements are present and regular. Rectangular trim boxes only approximate recessed triangular pediments; stepped side parapets are crude side boxes; transoms/signage absent.

## Regression / detail check
Regression/detail: openings regular, no invented dormers/chimneys; pediment silhouette is rectangular not triangular, parapet stepping barely legible in render.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt/fix); candidate.gltf (=stage-5) render compared with stage-3 render and nomination text/photos in cache-az4-1. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: footprint/model ~30x15 m (462 m2) still half the documented 100x100 ft lot depth; first storey should use full lot extent
footprintProblem: too-small

### Critique
Triangular pediments now replace rectangular trim, three-step side parapets/front cap and transoms are legible; two-storey front-half massing, paired central doors, storefront panes and regular upper casements match evidence. Depth discrepancy is footprint-bound and was not (correctly) overshot.

### Regression / detail check
vs stage-3: pediment silhouette corrected rectangular->triangular, openings stay regular, no invented dormers/chimneys/signage; parapet stepping improved, no regression.

## Re-judge after stage-5 fix (separate critical judge, not sculptor)

Candidate render (= rounds/stage-5.gltf, byte-identical) compared with nomination Section 7/photos in cache-az4-1 and with stage-3 render for regression. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: footprint/model ~30x15 m against nomination 100x100 ft lot with first storey using full lot extent; building still reads half-depth
footprintProblem: too-small

Stage-5 triangular pediments now read over the upper casements, stepped side parapets and front parapet cap are present, and storefront/door transoms were added, matching Section 7 (rusticated block, flat parapet roof, paired central doors, offset door, large display windows). Fix correctly did not overshoot the footprint to claim the full lot depth.

Regression/detail: no evidenced feature deleted; openings remain regular, no invented dormers/chimneys/signage; pediments are small but triangular, not rectangular trim. Remaining shortfall is footprint depth, not detail.
