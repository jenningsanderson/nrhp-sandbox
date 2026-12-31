---
nrhp_ref: 03001197
name: Schoolhouse at Truxton Canyon Training School
state: arizona
county: mohave
city: Valentine
address: AZ 66
gers_id: 7878aa34-5bcc-4c69-b794-47ef9d4281f0
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -113.66090588
lat: 35.38668289
eave_height_m: 7.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001197.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001197.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001197
sculpt: sculpt.py
anchor:
  lon: -113.66090588
  lat: 35.38668289
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000374f75c84d6a5cc019d5d8147eb14140df6b088e4b6a5cc09d2ff65e7cb141400f63d2df4b6a5cc044bc1a457bb1414057d350fe496a5cc0747401d479b14140ffbe3566486a5cc0ad32535a7fb14140ecee4b474a6a5cc07d7a6ccb80b14140987a27b04a6a5cc0bf6f32607fb14140f05d94ea4c6a5cc0a6553e1581b141405c2b908f4c6a5cc040b8a75082b141409ccc2ece4e6a5cc0105ce50984b14140a1e2ee62506a5cc066587b8e7eb14140614150244e6a5cc096b43dd57cb14140374f75c84d6a5cc019d5d8147eb14140
  bbox:
  - -113.6611564
  - 35.3865304
  - -113.6606689
  - 35.386842
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03001197 — Schoolhouse at Truxton Canyon Training School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix (judge HELD at stage 3; see JUDGE.md).

## Evidence

1903 Colonial Revival schoolhouse, brick & structural clay tile on granite foundation, stamped-metal/shingle roof; originally 1.5 stories with rear auditorium, front given second story 1924, new rear auditorium 1927-28; front entry double doors with fanlight+sidelights, hipped half-story dormer centred above entry, segmental arches over door/windows, 2/2 double-hung singly placed, five closely spaced side windows lighting classrooms, eight steps to entry ~5ft above grade. Photos 1-3 viewed (campus views).

## Match decision

Chosen GERS `7878aa34-5bcc-4c69-b794-47ef9d4281f0` v1, score 90.0, dist 0.0 m,
area 670.5 m², sources OpenStreetMap.
Point-in-footprint score90 dist0 area670.5m2, margin 90 over next; long plan = front block + rear auditorium.
Anchor = footprint ring vertex-mean (-113.66090588, 35.38668289), never the NRHP point
(-113.66092414999997, 35.38670479500007). Identity confidence: defensible (point-in/name/score).

## Model / stages / palette / heights

1. Massing: footprint-rooted 21.4×38.8 m block on footprint axes (u at 64.6°,
   front at +v unless noted), roof form per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence, on modelled walls.
3. Refinement: documented porch/arcade/dormer/chimney/cornice/signage-band features
   as in sculpt.py stage-3 comments; lettering not modelled.

5. Fix round (stage 5, addressing judge largest discrepancy): transverse junction collar separating front block from rear auditorium, granite foundation band, pilastered entry with entablature/fanlight, segmental-arch windows and five-window classroom rhythm on auditorium sides, wider raised steps. Regression check vs stage 3: openings kept on modelled walls, no unevidenced complexity added; identity/footprint flags above unchanged where noted.

Heights eave 7.6 m / total 10.2 m from form stories + photo proportion.
Palette wall [0.58, 0.32, 0.26, 1] / roof [0.35, 0.36, 0.38, 1] / accent [0.85, 0.83, 0.78, 1], texture brick, from evidence materials.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
the documented rhythm. Mapillary not used — NPS text/photos/form were sufficient
(or, where noted, text-only with photos not digitized).

## Judge reviews

# Judge — 03001197 Schoolhouse at Truxton Canyon Training School (Mohave County, az3-2)

Independent judge (did not sculpt this model). Evidence: nomination text/form + photos in cache-az3-2 (text-only/not-digitized where README notes it), candidate.gltf render via pipeline/render_gltf_png.py, sculpt.py feature code.
Scores order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/4 = 3.20
Verdict: HELD
Largest discrepancy: front block and rear auditorium merge under intersecting gable roofs; entry hierarchy is weak
footprintProblem: none

## Critique
Point-in footprint and long plan are convincing and the hipped dormer/fanlight are present, but brick/clay-tile material reads as plain tan, segmental arches and the five-window classroom rhythm are only generic, and the raised entry steps are barely visible. Silhouette is school-like, not specifically this phased 1903/1924/1927 building.

## Regression / detail check
Window/opening regularity checked in render and code: no irregular overlapping window regression beyond generic sparse rhythm noted above. Silhouette details checked against evidence (roof form, dormers, chimneys, porch/turret/canopy/portico as applicable; no statue-vs-spire or signage-lettering issue — lettering not modelled, acceptable at this scale). Complexity present is evidence-based; main defects are simplification/identity/footprint as scored, not added ornament.

## Re-judge (stage-5, independent)

Independent re-judge (did not sculpt or fix this model). Evidence: nomination text/form + photos in cache-az3-2, prior JUDGE.md + README, candidate.gltf (= rounds/stage-5.gltf, hash-checked) rendered via pipeline/render_gltf_png.py vs rounds/stage-3.gltf, sculpt.py stage-5 code. Scores order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 3/4/3/3/4 = 3.40
Verdict: HELD
Largest discrepancy: front block and rear auditorium still merge under oversized intersecting roofs; brick/clay-tile material reads plain tan
footprintProblem: none

### Critique
Junction collar, granite foundation band, pilastered entry with entablature/fanlight, segmental-arch and five-window classroom rhythm materially improve openings and phasing legibility on a point-in long footprint. Massing/roof proportions and material distinction remain generic for this phased schoolhouse.

### Regression / detail check
Vs stage-3: openings more regular and evidence-based, no overlapping-window regression. Dormer/fanlight silhouette retained; entry steps wider. Added collar/bands are documented phasing, not ornament.
