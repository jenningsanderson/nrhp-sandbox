---
nrhp_ref: '14000602'
name: U.S. Inspection Station--Beecher Falls, Vermont
state: vermont
county: Essex
city: Canaan
address: 1429 VT 253
gers_id: 9b7231a6-8ec9-4b0b-804e-b10541570d73
status: finished
held_reason: null
lon: -71.505990625
lat: 45.01274109166667
eave_height_m: 4.4
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000602.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000602.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000602
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 3.5
footprint_problem: porte-cochere canopy merged into the single Overture footprint; central front wall
  inferred at the footprint step (v=-0.4 in sculpt frame), canopy modelled over the merged outline
sculpt: sculpt.py
anchor:
  lon: -71.505990625
  lat: 45.01274109166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000005710b9cf60e051c0c27174f0a7814640c2bdd7b562e051c04464fd0ba98146409cd8e84166e051c092b64ce19c8146408bb84ac164e051c0c2267c009c814640f771d98d63e051c090d8ee1ea081464092dd167662e051c0c6a9317c9f814640c83b2c7961e051c073f38de89e8146402e07d56160e051c0a9c4d0459e814640a60f5d505fe051c0d1ef56f1a18146403a3fc57160e051c0ad5bf399a2814640bc314e8d61e051c0a1095e3ea381464015ede01662e051c071e1e58ea38146405710b9cf60e051c0c27174f0a7814640
  bbox:
  - -71.5062413
  - 45.0125733
  - -71.5058175
  - 45.0129714
publishable: true
---

# 14000602 — U.S. Inspection Station--Beecher Falls, Vermont

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence

- 2-story American-bond brick Colonial Revival centre, steep Dutch gambrel roof, 5 gabled dormers front and rear, two brick ridge chimneys (south fake), brick quoins (Section 7).
- 1-story four-bay brick garage wings, hipped roofs, semicircular arches over garage entries; flat porte-cochere over two lanes.
- Front 5 bays with paired entry doors; rear 13-bay programme with centre marble slab.
- Photos in Text PDF pp.21-27 (2006); Photos PDF is the not-digitized placeholder.

## Match decision

Chosen 9b7231a6 score 38.2, 1.8m, named 'United States Customs and Border Protection'; 44.7m programme (gambrel centre + two 4-bay brick garage wings) matches Section 7; front step in outline is the porte-cochere merged into the footprint. Rejected 1b4e893c (25.7m, 1890m2) as the factory/skybridge mass across VT 253 and c7369c44 (fire department) as neighbours. Anchor = footprint ring vertex-mean (-71.505990625, 45.01274109166667), never
the NRHP point (-71.50587589099996, 45.01262683500005). Identity: confident.
Footprint problem: porte-cochere canopy merged into the single Overture footprint; central front wall inferred at the footprint step (v=-0.4 in sculpt frame), canopy modelled over the merged outline.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination description + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; eave 4.4m,
   total 11.6m (see height note in `sculpt.py`).
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/plaques is a plain band/block, not modelled text; fine ornament is
bands/blocks.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.30/5** (massing_roof 3.5,
openings_bays 3.0, features 3.0, materials_color 3.5, footprint_fit 3.5).
Largest discrepancy: garage entries modelled as cream glazed fanlight arches
instead of solid roll-up doors under semicircular brick arches with marble
keystones; gambrel dormers too small/plain vs the photo's large
lunette-headed dormers with pilasters and entablatures.

Stage-5 changes, addressing that discrepancy first: all six garage entries
rebuilt as solid pale roll-up doors (stacked regular slat bands, no glazing
or spokes) inside semicircular brick arch surrounds with marble keystones;
the 10 gambrel dormers enlarged (1.6 m wide, 2.25 m tall) with
lunette-headed sash, square pilasters, entablature/frieze and sill, front
and rear. Also from the judge's next step: wing hips shallowed
(3.9→5.55 m), six cylindrical porte-cochere poles (was four) under a metal
(roof-material) canopy, paired entry doors split into two doors with
pilasters, continuous cornice and marble keystone, brick quoins added at the
garage-wing outer corners, and paired attic vents in both gambrel gables.

Regression/detail pass vs stage 3: front 5-bay, rear 13-bay, converted
south-wing bays, gable lunettes and all other openings unchanged and regular;
no unevidenced complexity added (every new feature is in Section 7/photos).
Rendered front elevation and isometric compared with the 2006 front photo:
solid arched garage doors, prominent lunette dormers, six canopy poles.
`candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg
`uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3
scores above kept, no new score claimed, status unchanged (held).**
