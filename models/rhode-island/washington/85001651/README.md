---
nrhp_ref: '85001651'
name: Rathbun House
state: rhode-island
county: Washington
city: North Kingstown
address: 343 Beacon Dr.
gers_id: 2d8ecdf6-b6a0-4509-a7be-7b8f823826c9
overture_version: 4
status: finished
lon: -71.5050771
lat: 41.572412875
eave_height_m: 3.0
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001651.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001651.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001651
sculpt: sculpt.py
anchor:
  lon: -71.5050771
  lat: 41.572412875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d5a1896654e051c071b1fdbf45c9444052955bff53e051c037b9292f43c94440dc9843f751e051c0f5dd08e643c944405fa5715e52e051c0c495b37746c94440d5a1896654e051c071b1fdbf45c94440
  bbox:
  - -71.5051514
  - 41.5723628
  - -71.5050028
  - 41.572463
publishable: true
held_reason: null
footprint_problem: none
review_status: sculptor only - awaiting independent judge; no score claimed
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: e26ff035-60f1-4a50-910a-7453d9559172
  judge_agent: 60d3e22d-f2c7-40f9-9681-fcce2b84390e
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 85001651 — Rathbun House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` (`render.png`)
and compared with the nomination photos. **Sculptor only — awaiting independent
judge; no score claimed. Status held.**

## Evidence (nomination Section 7 read; photos viewed)

- Mid-18th-century 1.5-storey five-bay centre-chimney house under steep gable roof, unpainted shingles, flat corner boards, heavy cornice moulding, simple south entry slightly off centre, 2/1 sash, rebuilt brick chimney and concrete-block foundation (Section 7).
- Photo p.1 viewed: weathered shingle walls/roof, white-trimmed windows, south five-bay front, gable end two windows plus attic window.

## Match decision

Chosen top 2d8ecdf6 score 36.7 (>=34) dist 3.3m area 93.3m2; rejected small outbuildings 8e6640cc/5a5cd752. Identity: strong, held pending judge.
Chosen GERS 2d8ecdf6-b6a0-4509-a7be-7b8f823826c9 (Overture version 4, score 36.7,
dist 3.3m, area 93.3m2). Anchor = footprint ring vertex-mean
(-71.50507710000, 41.57241287500), never the NRHP point (-71.50504373799998, 41.57249095800006).
Mapillary panorama search around the NRHP point returned no coverage, so no
Mapillary imagery was used and no Mapillary attribution applies.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 3.0m/ridge 6.4m from 1.5 storeys, steep roof and Overture ML height 6.64m.
Gaps/inference: unseen elevations follow the documented rhythm; fine ornament
is bands/blocks; lettering, if any, is a plain band, not modelled text.

## Judge reviews

# Judge — 85001651 Rathbun House

Final scores: 4/3.5/3.5/3/4 = 3.6
Verdict: PASS
Largest discrepancy: Walls render light tan instead of the dark unpainted shingles in the photo, though form and openings are right.
footprintProblem: none

Independent critical judge (did not sculpt); nomination Section 7 text and main photo(s) in cache-washington-6 viewed, render.png viewed. Pass bar: mean >= 3.5 AND no category < 3 AND footprint >= 3. Categories: massing/openings/features/materials/footprint.

## Justification
- Massing 4: 1.5-storey steep flank-gable block, proportions and central rebuilt chimney match Section 7 and photo closely.
- Openings 3.5: South five bays with slightly off-centre door, gable-end pair plus attic window coded as documented; windows bowtie-shaded and trim not white-readable.
- Features 3.5: Flat corner boards and heavy cornice band present; simple entry correctly unadorned.
- Materials 3: Shingle texture specified and roof tone plausible, but wall colour renders pale tan vs dark weathered shingle walls/roof in photo; foundation red-brown vs concrete block.
- Footprint 4: Strong match (36.7, 3.3 m, 93.3 m2, README).

## Regression / detail pass
No over-complication or silhouette-detail error; only bowtie window triangulation makes regular 2/1 sash look crossed/irregular.

## Concrete fixes
1. Darken wall shingle colour substantially and lighten window trim to white.
2. Recolour foundation concrete grey; keep chimney brick.
3. Fix window plane triangulation/shading.
