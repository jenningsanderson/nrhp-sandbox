---
nrhp_ref: '80000080'
name: William Waterman House
state: rhode-island
county: Kent
city: Coventry
address: RI 102
gers_id: 5a9f1220-7fe3-431b-b9af-24ac567d7157
overture_version: 4
status: held
lon: -71.69683880000001
lat: 41.703697549999994
eave_height_m: 6.3
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000080.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000080.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000080
sculpt: sculpt.py
anchor:
  lon: -71.69683880000001
  lat: 41.703697549999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003bf3bc6598ec51c03fe65ebb0fda444005af4cae98ec51c055d4056113da444012ead8f797ec51c06d44e68013da44406516461f98ec51c0bfc63f7d15da4440cf92b6a79aec51c0d77ed70c15da4440b1aab9379aec51c0da4e006a0fda44403bf3bc6598ec51c03fe65ebb0fda4440
  bbox:
  - -71.6969394
  - 41.7035954
  - -71.6967754
  - 41.7037808
publishable: false
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: one-of-several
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
  sculptor_agent: c5aa9676-f30b-4178-88e5-62e58fc1d84d
  judge_agent: b5b6f7d0-724d-447c-a049-968aa57275e5
  fix_agent: 49e82177-ba9c-47ff-b031-b377dcaa5c06
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 80000080 — William Waterman House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (cache render-80000080.png)
and compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- Late-18th-c. two-and-one-half-storey five-bay centre-chimney gable dwelling facing east, timber frame vertical plank + clapboards, granite-block foundation front/sides (photo 1 from southeast).
- Small one-storey two-bay ell south side with lean-to shed rear, end chimney in photo; central doorway pedimented portico on slender columns, paired Doric pilasters (outer fluted), semicircular fanlight, barrel-vault portico ceiling.
- 12/12 sash facade/north (centre second-storey 12/8 over portico pediment), 9/9 rear/south, projecting window frames, narrow lintels first floor, second-storey caps project from cornice.

## Match decision

Chosen candidate 0 (5a9f1220) score 54.1 dist 15.9m polygon-overlap 1.00 area 200.6m2: main+ south ell plan converges. Rejected polygon-overlap outbuildings/1926 house candidates 1-4 north/east. Footprint step at east ell/main junction approximate, flagged.
Chosen GERS 5a9f1220-7fe3-431b-b9af-24ac567d7157 (Overture version 4, area 200.6m2).
Anchor = footprint ring vertex-mean (-71.69683880000001, 41.703697549999994), never the NRHP
point (-71.69711375831929, 41.70382944873603). Mapillary panorama search was
checked where identity was in doubt (Greene/Bowen: 0 panoramas in radius, so
no Mapillary imagery used; no attribution owed).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 6.3m /
   total 9.1m from documented storeys/form and photos
   (Overture height: 4.064227104187012).
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering/signage is plain bands, not modelled text.

## Stage 5 (fix round, 2026-12-30)

Judge HELD 3.20; largest first: modestly clipped main/ell rectangles toward
the footprint diagonals (main u -7.8..4.9, ell u -5.8..2.4, lower ell ridge).
The diagonal footprint edges were not followed literally: nomination and
photo 1 show a rectangular five-bay house, so the diagonals read as polygon
simplification, documented here rather than modelled as a hexagonal house.
Added ell rear lean-to shed, south-wall windows (main + ell), paired Doric
pilasters, brick chimneys and granite-grey foundation. Regression: bbox
shrinks 0.2 m in plan, five-bay rhythm regular. `rounds/stage-5.gltf` =
candidate, verified with `~/.local/bin/uv run python sculpt.py`; re-rendered
`judge-render.png`. Awaiting independent re-judge; no new score claimed,
front matter unchanged.

## Judge reviews

# Judge review — 80000080 William Waterman House

Independent critical judge (did not sculpt). Scored against nomination
Section 7 text + photos in cache-kent-4 and `judge-render.png` rendered
from `candidate.gltf` with `pipeline/render_gltf_png.py`; `README.md` and
`sculpt.py` read. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Note: judge renderer shows textured wall material as beige (it ignores
baseColorTexture); materials scored from sculpt.py WALL/TEXTURE values.

Final scores: 3.5/3.5/3/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: Rectangular main+ell blocks overfill diagonal/hexagonal footprint corners, especially west ell wall and NW main corner
footprintProblem: partial

## Per-category justification

- Massing/roof 3.5/5: 2.5-storey five-bay centre-chimney gable main block facing east + small 1-storey south ell with end chimney matches photo 1 (southeast view). Deductions: lean-to shed at ell rear absent; ell roof gable vs photo lower pitch; main block 13.0 m deep (u -8..5) bulky vs footprint diagonal.
- Openings/bays 3.5/5: East facade 5 bays x 2 floors + central door regular, centre upper window over portico, ell 2 east windows, north 3x2, rear 3. Deductions: south main wall/ell south wall blank; sash proportions generic (12/12 vs 9/9 not distinguished, acceptable at scale).
- Features 3/5: Pedimented portico on 2 slender columns, fanlight arch, lintel boxes, steps, cornice band present. Deductions: paired Doric pilasters absent; portico pediment pyramid coarse; barrel-vault ceiling not modelled (acceptable).
- Materials/color 3.5/5: White clapboard wall texture correct (render beige is texture artefact), dark roof. Deductions: chimneys/foundation near-black accent vs brick chimney/granite-block foundation.
- Footprint fit 2.5/5: Footprint is diagonal hexagon (u -8.4..5.3, v -11.3..9.2 with slanted east/west edges); model rectangles u -8..5/v -3.5..9 and u -6..2.6/v -11..-3.5 overfill NW, SE and west-ell corners by up to ~2 m. Junction step approximate as flagged.

## Identity assessment

Identity confident: candidate 0, polygon overlap 1.00, main+south ell plan converges, outbuildings/1926 house rejected. Footprint problem is plan-shape fidelity, not identity.

## Regression/detail check

No regression; five-bay rhythm regular, portico detail evidence-based. Chimneys correct silhouette, no finial/spire confusion.

## Concrete fix instructions (fix round)

1. Clip main/ell rectangles to footprint diagonal edges or document why footprint diagonal is survey error with evidence.
2. Add ell lean-to rear shed and south-wall windows; paired Doric pilasters.
3. Brick-colour chimneys, granite-grey foundation.

## Re-judge (stage-5, independent, 2026-12-30)

Independent re-judge (did not sculpt stage-5). Evidence: prior JUDGE/README/
sculpt.py, nomination Section 7 + photos in cache-kent-4, `judge-render.png`;
candidate.gltf hash-identical to rounds/stage-5.gltf. Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Scores are
massing/openings/features/materials/footprint. Renderer ignores
baseColorTexture (walls beige); materials scored from sculpt.py values.

Re-judge scores: 3.5/3.5/3.5/3.5/2.5 = 3.30
Verdict: HELD
Largest discrepancy: Rectangular main block still overfills the diagonal
footprint (only ~84% of its rectangle inside the polygon, checked in sculpt
frame; ell lean-to ~48% inside), the modest 0.2 m clip notwithstanding
footprintProblem: partial

- Massing/roof 3.5/5: 2.5-storey five-bay centre-chimney gable main block
  facing east, 1-storey south ell with end chimney and rear lean-to shed now
  present, matching photo 1. Main block still bulky against the diagonal.
- Openings/bays 3.5/5: East 5 bays x 2 floors + central door, ell east pair,
  north 3x2, south main + ell windows added; no blank elevations. Sash
  proportions generic.
- Features 3.5/5: Pedimented portico on 2 slender columns, paired Doric
  pilasters, fanlight arch, lintel boxes, steps, cornice band. Portico
  pediment still a coarse pyramid.
- Materials/color 3.5/5: White clapboard wall, dark roof, brick chimneys,
  granite-grey foundation band on the main block.
- Footprint fit 2.5/5: Nomination/photo show a rectangular house, so not
  modelling a hexagonal house is defensible, but footprint fit is scored
  against the footprint: NW/SE/west-ell corners still overfill by up to ~2 m.
  Identity itself is confident; plan-shape fidelity is below the bar.
- Regression/detail: Bbox shrinks 0.2 m in plan vs stage-3; five-bay rhythm
  regular, added detail evidence-based, chimneys correct silhouette, no
  finial/spire confusion. HELD on footprint fit only.
