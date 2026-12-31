---
nrhp_ref: '78000017'
name: Joseph Jeffrey House
state: rhode-island
county: Washington
city: Charlestown
address: S of Carolina on Town House Rd.
gers_id: dc5d39b4-c0bc-41b5-8396-0cb28eb4199b
overture_version: 2
status: finished
lon: -71.6645305
lat: 41.42994491666667
eave_height_m: 2.9
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000017.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000017.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000017
sculpt: sculpt.py
anchor:
  lon: -71.6645305
  lat: 41.42994491666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000005b88c4f388ea51c00800338408b7444072ca92ef88ea51c02739bb1006b74440fd5a4d8d86ea51c08c74f51906b744403817da9486ea51c0d128b8b30ab7444002a2bb7f87ea51c07e2a5db00ab74440afa3607c87ea51c0857d3b8908b744405b88c4f388ea51c00800338408b74440
  bbox:
  - -71.6646089
  - 41.4298726
  - -71.6644624
  - 41.4300141
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.5
  - 4.0
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: bcb80fba-9075-420f-9860-e376799e1258
  judge_agent: 15d7447e-98d9-4940-a156-b246223490c4
  fix_agent: de007d5f-1b9b-4661-9c0f-bacd8758fd2f
  rejudge_agent: 86e4b71c-a9f6-41a2-9eb0-bd3a3fd17737
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000017 — Joseph Jeffrey House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified exit 0 with `~/.local/bin/uv run python sculpt.py`
on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (cache render-78000017.png)
and compared with nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- Early-18th-c. one-and-a-half-storey gambrel-roof centre-chimney frame house 28x40 ft, joined at northeast to smaller one-storey gable-roof ell; fieldstone foundation east, granite sills west (photo 1 from southeast).
- Weathered natural wood shingle walls/roof except clapboarded west wall; five-bay facade, central entrance with small transom, 6/9 sash; west wall 6/6 under splayed lintels.
- Shed dormers with casements added this century: three on facade, one north. Modern triple window in east attic, quadruple (one blind) centred north; ell irregular fenestration.

## Match decision

Chosen candidate 0 (dc5d39b4) score 39.4 dist 0.6m area 132.5m2: L-plan south main block 12.2x8.3m (=40x28ft documented) + northeast ell, exact convergence. Rejected 18.6/80.6m2 neighbours 32-33m east (carriage house/outbuilding scale).
Chosen GERS dc5d39b4-c0bc-41b5-8396-0cb28eb4199b (Overture 2026-12-16.0 version 2, area 132.5m2).
Anchor = footprint ring vertex-mean (-71.6645305, 41.42994491666667), never the NRHP point [-71.66445607299994, 41.42993522200004].

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 3.0m /
   total 6.6m from documented storeys/form and photos
   (Overture height: 5.030325412750244).
Gaps/inference: Gambrel profile hand-built from documented form; shed dormers are plain boxes with shed caps, casement detail not modelled. Unseen elevations follow the documented
rhythm; fine ornament is bands/blocks; lettering/signage is plain bands,
not modelled text.

Stage-5 (judge fixes): gambrel rebuilt with clear break (steep lower/shallow upper slope); five equal bays, central door+transom; three facade + one north shed dormers with casement divisions; east attic triple window; weathered dark shingle walls/roof, pale clapboard west wall only; shutters; ell lowered. Panelized walls/roofs; explicit colours.

## Judge reviews

# JUDGE — 78000017 Joseph Jeffrey House

Final scores: 3/2.5/3/2.5/4.5 = 3.1
Verdict: HELD
Largest discrepancy: The five-bay facade does not read — door offset with two oversized windows — and the gambrel profile is too weak to identify.
footprintProblem: none

Scores are massing/openings/features/materials/footprint, judged independently against nomination Section 7 text and photos in cache-washington-4 and the sculptor render (render-78000017.png); no render.png was in the building dir. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3.

## Justification

- Massing 3: 1.5-storey main block plus smaller northeast ell and centre chimney are present, but the roof reads as a steep gable with a shallow skirt rather than the documented gambrel in photos 1/3, and the ell eave/roof sits high.
- Openings 2.5: Section 7 gives a five-bay facade with central entrance and 6/9 sash; render shows an off-centre door and two large dark windows. Only two of three facade shed dormers read, and the east attic triple window collapses to one dark shape.
- Features 3: shed dormers, boxy chimney and foundation band are attempted; casement detail, splayed lintels and shutters seen in photo 3 are absent.
- Materials 2.5: walls are pale beige where the house is weathered natural (dark) wood shingle on walls and roof, clapboard only on the west wall; that distinction is not modelled.
- Footprint 4.5: L-plan 12.2x8.3 m main block equals documented 40x28 ft plus northeast ell; match convergence is exact and identity is not provisional.

## Regression / detail pass

Regular five-bay rhythm made irregular/oversized; gambrel silhouette simplified toward a plain gable. Dormer boxes are plain but not over-complicated.

## Concrete fixes

1. Rebuild the roof with a clear gambrel break (steep lower slope, shallower upper slope) matching photo 3.
2. Restore five equal bays: central door with transom, two 6/9 windows each side at one size/height.
3. Show three facade shed dormers plus the north dormer, with casement divisions.
4. Darken walls/roof to weathered shingle, keep only the west wall clapboard-pale, and add shutters.

## Independent re-judge — stage-5
Re-judge scores: 4/3/3.5/4/4.5 = 3.8
Verdict: PASS
Largest discrepancy: The three facade dormers read as small gabled dormers rather than the documented shed dormers with casements.
footprintProblem: none
Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3; otherwise HELD.
Justification: Massing 4: the gambrel fix is implemented with a clear steep-lower/shallow-upper break matching photo 1, centre chimney present, and the northeast ell is lowered and distinct; no stage-3 regression. Openings 3: five-bay rhythm with central door and steps now reads and the east attic triple window is present, but sash render narrow/X-shaped and dormer casements are not legible. Features 3.5: three facade dormers plus shutters and foundation band are present; dormers look gabled not shed, and splayed lintels remain token. Materials 4: walls and roof are now weathered dark shingle as documented, with the pale clapboard west wall not visible in this view. Footprint 4.5: L-plan main block equals documented 40x28 ft plus ell, exact convergence, identity not provisional. Pass bar met. Candidate.gltf hash-matches rounds/stage-5.gltf (verified sha256).
