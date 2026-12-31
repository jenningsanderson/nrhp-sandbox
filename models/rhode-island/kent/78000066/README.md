---
nrhp_ref: '78000066'
name: West Greenwich Baptist Church and Cemetery
state: rhode-island
county: Kent
city: West Greenwich Center
address: Plain Meeting House and Liberty Hill Rds.
gers_id: 16ddec36-cad8-4ba1-a58b-b1ba87b09eb0
overture_version: 4
status: finished
lon: -71.752430575
lat: 41.63788535
eave_height_m: 4.3
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000066.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000066.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000066
sculpt: sculpt.py
anchor:
  lon: -71.752430575
  lat: 41.63788535
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000009321229026f051c0c3352d67a5d14440b6af4d7427f051c06ecf3d35a8d14440a99f371529f051c033a31f0da7d14440bcb1a03028f051c088090f3fa4d144409321229026f051c0c3352d67a5d14440
  bbox:
  - -71.7525075
  - 41.6378249
  - -71.7523537
  - 41.6379458
publishable: true
held_reason: null
footprint_problem: unsure-match
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: c5aa9676-f30b-4178-88e5-62e58fc1d84d
  judge_agent: b5b6f7d0-724d-447c-a049-968aa57275e5
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000066 — West Greenwich Baptist Church and Cemetery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (cache render-78000066.png)
and compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- c.1822-25 modest rectangular one-storey clapboard church, no belfry/steeple, gable end to road, two doors in south gable end (photo 1), stone foundation, small chimney at rear gable peak in photo.
- All windows double-hung 6/6 with solid wood shutters (shuttered in photo); plain molded Federal gable cornice with returns, wide corner boards, unmolded frieze, cornice-topped wide-board doorways, plain board window trim (vernacular Greek Revival).
- Single audience room, pulpit opposite entrances; closed high window centre of north/rear wall. Sign board between south doors/windows in photo (lettering not modelled).

## Match decision

Chosen candidate 0 (16ddec36) score 34.2 dist 5.8m area 94.9m2: 9.1m gable front x 10.5m depth rectangle at Plain Meeting House/Liberty Hill intersection converges. Rejected neighbours 89-152m.
Chosen GERS 16ddec36-cad8-4ba1-a58b-b1ba87b09eb0 (Overture version 4, area 94.9m2).
Anchor = footprint ring vertex-mean (-71.752430575, 41.63788535), never the NRHP
point (-71.75236479799997, 41.63779871500003). Mapillary panorama search was
checked where identity was in doubt (Greene/Bowen: 0 panoramas in radius, so
no Mapillary imagery used; no attribution owed).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 4.3m /
   total 7.8m from documented storeys/form and photos
   (Overture height: 4.592249393463135).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text.

## Judge reviews

# Judge review — 78000066 West Greenwich Baptist Church and Cemetery

Independent critical judge (did not sculpt). Scored against nomination
Section 7 text + photos in cache-kent-4 and `judge-render.png` rendered
from `candidate.gltf` with `pipeline/render_gltf_png.py`; `README.md` and
`sculpt.py` read. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Note: judge renderer shows textured wall material as beige (it ignores
baseColorTexture); materials scored from sculpt.py WALL/TEXTURE values.

Final scores: 4/3.5/3/3.5/4.5 = 3.70
Verdict: PASS
Largest discrepancy: Solid shutters modelled only on east side wall and sign board is a plain dark slab, so west elevation and south front detail are incomplete
footprintProblem: assumptive

## Per-category justification

- Massing/roof 4/5: Modest rectangular 1-storey gable church, gable end to road, no belfry/steeple, eave 4.3/ridge 7.8 m, rear gable-peak chimney - matches photo 1 proportions and Section 7. Minor: roof pitch slightly steep vs photo.
- Openings/bays 3.5/5: Two south doors, centre south window + gable window, 4 windows/side wall, closed high north window - all documented positions, regular rhythm. Deduction: side windows tall/narrow vs 6/6 sash in photo; door/window trim plain.
- Features 3/5: Corner boards, eaves band, door cornice boxes, sign board slab between doors, steps present. Deductions: shutters only east side (west side none, south none); sign lettering not modelled (acceptable, plain band); Federal gable cornice returns absent.
- Materials/color 3.5/5: White clapboard wall texture correct (render beige is texture artefact), dark roof/shutters/foundation accent appropriate. Deduction: foundation near-black vs stone grey.
- Footprint fit 4.5/5: Model rectangle exactly fills footprint (u -4.6..4.6, v -5.3..5.3, 9.2x10.6 m); only steps project. Excellent plan fit.

## Identity assessment

Assumptive nearest footprint (5.8 m, score 34.2) but size/orientation at Plain Meeting House/Liberty Hill intersection converge and neighbours 89-152 m away; identity provisional-flagged yet no contradiction. Cemetery not modelled, church only - correct scope.

## Regression/detail check

No regression stage 1->3; windows regular, no irregular complexity. Silhouette correct: no belfry/steeple invented, chimney at rear peak as photographed, sign is plain slab not fake lettering.

## Concrete fix instructions (fix round)

1. Add shutters to west and south windows to match east side/photo.
2. Add gable cornice returns; stone-grey foundation.
3. Optional: widen side sash slightly toward 6/6 proportions.
