---
nrhp_ref: '96001055'
name: Fulbright, Thomas, House
state: arizona
county: pinal
city: Florence
address: 75 S. Matilda St.
gers_id: 6be17167-1110-462c-a949-61c97e972dca
overture_version: 4
status: finished
held_reason: null
lon: -111.3839551
lat: 33.030615
eave_height_m: 3.6
total_height_m: 5.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001055.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001055.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001055
sculpt: sculpt.py
anchor:
  lon: -111.3839551
  lat: 33.030615
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000bb29e5b592d85bc09a6a1ca0ea8340400e2840b992d85bc08f667627e9834040324976b691d85bc0e869c020e9834040384e65ac91d85bc0bcd86ac5ed8340407fc6e0bc93d85bc0741200d2ed834040f02202c493d85bc04167d2a6ea834040bb29e5b592d85bc09a6a1ca0ea834040
  bbox:
  - -111.3840189
  - 33.030552
  - -111.3838912
  - 33.0306952
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96001055 — Fulbright, Thomas, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix; judge stage-3 scores in JUDGE.md, no final scores claimed.

## Evidence

Thomas Fulbright House 1933-34, Section 7 + photos: Mission/Spanish Colonial Revival, adobe stucco plain white walls, red-orange curved clay tile moderate-pitch gabled roof, prominent south chimney rising ten feet above roof with exposed flue tiles, decorative round tile vent pipes in gables, Fenestra steel casements with dark green awnings, heavy planked batten front door with oval top, adobe perimeter wall and garages (not modelled).

## Match decision

Chosen GERS `6be17167-1110-462c-a949-61c97e972dca` v4, score 38.8, dist 1.2 m,
area 154 m², sources Microsoft ML Buildings, margin 38.4 over next
candidate (score 0.4, 196 m²).
awaiting judge. Anchor = footprint ring vertex-mean (-111.3839551, 33.0306150), never the NRHP point
(-111.38403162199995, 33.03063207400004).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-rectangles on footprint axes (u at 89.2°,
   modelled extent 15.7×11.7 m, front -v), roof form per evidence;
   cross-gables kept as intersecting gables where documented.
2. Openings/features: bay rhythm, doors and windows on the modelled walls
   (never bounding-box walls), porch/veranda attached to its wall where documented.
3. Refinement: documented defining features (porch piers/columns, tower, sign
   band, awnings, chimneys/dormers only where evidenced), bands and steps.

Palette wall [0.94, 0.92, 0.88, 1] / roof [0.72, 0.38, 0.24, 1] / accent [0.16, 0.32, 0.24, 1], texture stucco,
from the documented materials above (not generic tan). Heights eave 3.6 m /
total 6.2 m from nomination form, photo proportion and Overture height
4.016656398773193. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos (inventory form in the
Photos PDF where Text is not digitized) were sufficient.
5. Stage-5 fix (az4-3, addressing judge largest discrepancy): moderate roof pitch (total 6.2->5.7 m), dense casements with dark-green awnings front and side, oval-top plank door, round tile vents in both gables, south chimney with flue tiles. Regression check vs stage-3: openings regular and on modelled walls only, no added complexity without evidence; documented features retained/enlarged, overscale merged mass removed where flagged.

## Judge reviews

# Judge review — 96001055 Fulbright, Thomas, House

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7/description + Photos PDF from cache-az4-3, candidate.gltf render via pipeline/render_gltf_png.py, README evidence/match decision and sculpt.py feature calls. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: roof pitch steep and openings sparse; prominent south chimney is present but round tile vent pipes and oval-top plank door not legible
footprintProblem: none

## Critique
White stucco walls, red-orange clay tile gabled roof, tall chimney, dark-green awnings over steel casements and footprint 154 m2 (score 38.8, 1.2 m) match Section 7/photos well. Just below pass bar on massing/openings detail; perimeter wall/garages correctly not modelled.

## Regression / detail check
Windows regular with awnings; silhouette cross-gable+chimney correct, vent-pipe detail missing, no dormer/signage expected.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: round tile vent pipes and oval-top plank door remain small, though present; perimeter wall/garages correctly not modelled
footprintProblem: none

### Critique
White stucco walls, moderate-pitch red-orange clay tile gabled roof, prominent south chimney with flue tiles, dense Fenestra casements with dark-green awnings and footprint 154 m2 (score 38.8, 1.2 m) match Section 7/photo well. Palette from README, renderer texture-blind.

### Regression / detail check
Regression/detail: roof pitch lowered, openings densified/regular, awnings/chimney/vents/door retained or added with evidence vs stage-3. No unevidenced complexity, black bands, detached or mangled dormers; vent discs small but correct detail.
