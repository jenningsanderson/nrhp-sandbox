---
nrhp_ref: '85000627'
name: Miller, William Davis, House
state: rhode-island
county: Washington
city: Wakefield, South Kingstown
address: 130 Main St.
gers_id: 80d02f22-f3de-4745-bea7-21c6549003b4
overture_version: 4
status: finished
lon: -71.506896725
lat: 41.43613354
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000627.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000627.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000627
sculpt: sculpt.py
anchor:
  lon: -71.506896725
  lat: 41.43613354
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001500000042c1d6b672e051c0b849fbd5d2b74440e9a683ab72e051c0235c12b1d2b7444072b8a00873e051c01dfbfe72d2b74440fb9bab4173e051c0415b1833d3b74440dc93d11275e051c0b8358efdd1b74440acb310d374e051c0e2a0ce26d1b7444065355d4f74e051c0ee34e37ed1b74440e9ff0bba73e051c08470bb86cfb74440c6747c0f72e051c09b221ba3d0b74440d85537cd71e051c0605221c3cfb74440929b3cc06ee051c06b0e10ccd1b7444080ba81026fe051c0a6de09acd2b7444093b87d456de051c0e10a28d4d3b744409847a3a76de051c087a5811fd5b7444087c5a86b6de051c06f91c547d5b74440b058c3456ee051c050e27327d8b74440c16158b46fe051c08c5c8132d7b74440b5711f146fe051c0226a4716d5b744406e4cf49e6fe051c02e1801bad4b74440fc06dca96fe051c0c305eaded4b7444042c1d6b672e051c0b849fbd5d2b74440
  bbox:
  - -71.5071456
  - 41.4360207
  - -71.5066694
  - 41.436284
publishable: true
held_reason: null
footprint_problem: none
review_status: stage-5 fix round applied per JUDGE.md; awaiting independent re-judge;
  no score claimed
quality:
  verdict: PASS
  score: 3.7
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: e26ff035-60f1-4a50-910a-7453d9559172
  judge_agent: 60d3e22d-f2c7-40f9-9681-fcce2b84390e
  fix_agent: 62b721f1-e920-47eb-96b2-9a48b43d2d1a
  rejudge_agent: 4a1a37f5-5449-49a8-96f8-686e4105feb7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85000627 — Miller, William Davis, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- 1934-35 neo-Georgian/French Norman, 2.5-storey U-plan whitewashed rose brick, high hipped textured-slate roofs, five brick chimneys, low stone foundation, five-bay main block, recessed hyphens to two-bay flanking dependencies, east/west axis (Section 7).
- North entrance front: central three-bay pediment with oculus, Regency latticework portico; south street elevation symmetrical five-bay centre forward of wings, central roof oculus, low stone terrace and four double French doors; sash generally 4/6, segmental brick arches. Photos pp.1,3 viewed north and south.

## Match decision

Chosen top 80d02f22 score 42.0 (>=34) dist 28.0m area 426.2m2, polygon-overlap 1.00; U-plan footprint north of NRHP point converges with main house, rejected southern polygon candidates as estate/neighbour buildings. Identity: strong, held pending judge.
Chosen GERS 80d02f22-f3de-4745-bea7-21c6549003b4 (Overture version 4, score 42.0,
dist 28.0m, area 426.2m2). Anchor = footprint ring vertex-mean
(-71.50689672500, 41.43613354000), never the NRHP point (-71.50695509511952, 41.43577610470768).
Mapillary panorama search around the NRHP point returned no coverage, so no
Mapillary imagery was used and no Mapillary attribution applies.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/hip ridge 9.8m from 2.5 storeys and photos; Overture ML height 7.44m under-reads high slate roof.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering, if any, is a plain band, not modelled text.

## Stage-5 fix round (per JUDGE.md concrete fixes)

Readable north three-bay pediment with ringed oculus; Regency lattice
portico (posts, lattice side/frieze panels, flat roof); chimneys recoloured
pale rose brick, foundation stone trim with brick water table, walls lightened
to whitewashed rose; south roof oculus gablet, segmental-arch heads, glazed
French-door pairs; dependencies/hyphens lowered, slimmed and recessed.
Tranche-wide: long walls/roof slopes segmented into bays and opening planes
offset proud of walls so regular sash no longer bowtie-triangulates in
painter-sorted renders; accent colour no longer misused for chimneys/
foundations (glazing uses roof-dark). Verified: `uv run python sculpt.py`
exit 0, `rounds/stage-5.gltf` hash matches `candidate.gltf`, `render.png`
(z-buffer, principal facade) viewed against nomination photo. Status held,
publishable false, no scores.

## Judge reviews

# Judge — 85000627 Miller, William Davis, House

Final scores: 3.5/3.5/3/3/4 = 3.4
Verdict: HELD
Largest discrepancy: North pediment-with-oculus and Regency lattice portico — the entrance-front identity in photo 1 — are only token geometry and invisible in render.
footprintProblem: none

Independent critical judge (did not sculpt); nomination Section 7 text and main photo(s) in cache-washington-6 viewed, render.png viewed. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3. Categories: massing/openings/features/materials/footprint.

## Justification
- Massing 3.5: U-plan main block, recessed hyphens and flanking dependencies with hipped roofs and five chimneys match Section 7 and photos 1/3; dependencies read too tall/blocky and hyphens too deep, main hip a little low/flat.
- Openings 3.5: Five-bay north/south fronts, dependency windows and four south French doors are coded; render shows them sparse/bowtie and south oculus is absent.
- Features 3: Central pediment, disc oculus, two portico columns and terrace exist in code but do not read; no latticework, segmental arches, or dentil/cornice detail.
- Materials 3: Rose-beige brick and slate-grey roof approximate whitewashed rose brick/textured slate; chimneys and foundation are dark green accent, plainly wrong vs pale brick chimneys in photos.
- Footprint 4: Strong match (score 42, U-plan convergence, README); no footprint problem.

## Regression / detail pass
No over-complication; the opposite — regular five-bay sash made sparse/irregular-looking by bowtie window triangulation, and pediment/oculus silhouette detail lost. Chimney colour is a material regression.

## Concrete fixes
1. Build readable north three-bay pediment with circular oculus and lattice portico (posts + lattice panels + flat roof).
2. Recolour chimneys/foundation pale brick/stone; lighten walls toward whitewashed rose.
3. Add south central roof oculus, segmental-arch heads, and make French doors glazed pairs; fix window triangulation shading.
4. Lower/slim dependencies and hyphens to photo proportions.

## Independent re-judge — stage-5
Re-judge scores: 4/3.5/3.5/3.5/4 = 3.7
Verdict: PASS
Largest discrepancy: The lattice portico roof is wider and darker than the small Regency portico in photo 1, slightly overpowering the north entrance.
footprintProblem: none

Justification: Hash verified candidate.gltf == rounds/stage-5.gltf. Massing 4: U-plan five-bay main block, recessed hyphens and two-bay flanking dependencies under high hipped roofs with five chimneys match Section 7 and photos 1/3; dependencies/hyphens lowered and slimmed since stage-3, though dependencies still read a touch tall. Openings 3.5: regular five-bay north/south sash now reads cleanly (bowtie shading fixed), segmental-arch heads and glazed French-door pairs added; south roof oculus is coded but not visible in the principal-facade render. Features 3.5: the stage-3 identity loss is repaired — readable three-bay north pediment with ringed oculus and a lattice-sided portico with posts and flat roof, per Section 7/photo 1; portico roof is oversized relative to photo. Materials 3.5: walls lightened toward whitewashed rose brick, chimneys pale rose brick and foundation stone with brick water table replace stage-3's dark-green accent; slate roof reads flat blue-grey rather than textured slate. Footprint 4: strong U-plan match (score 42, polygon overlap 1.00, README), no identity flag. No regression or over-complication; regular sash rhythm restored.
