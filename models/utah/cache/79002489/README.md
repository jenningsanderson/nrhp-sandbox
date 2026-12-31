---
nrhp_ref: 79002489
name: Logan LDS Sixth Ward Church
state: utah
county: cache
city: Logan
address: 395 S. Main St.
gers_id: 81cd8e20-cb97-4a8e-8b14-bf1045488660
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.83584065000001
lat: 41.724315616666665
eave_height_m: 10.5
total_height_m: 22.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002489.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002489.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002489
anchor:
  lon: -111.83584065000001
  lat: 41.724315616666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000082a7357282f55bc0adaf647db9dc444088c32d7a82f55bc04573ae72b2dc444033e4333479f55bc0fe7e315bb2dc444021a7542e79f55bc09c926236b7dc4440547424977ff55bc03d8a2947b7dc44409535a0947ff55bc071f3d775b9dc444082a7357282f55bc0adaf647db9dc4440
  bbox:
  - -111.8360887
  - 41.724193
  - -111.8355213
  - 41.7244107
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002489 — Logan LDS Sixth Ward Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1907/1910 Gothic cream-brick/concrete chapel rectangular 45x114 ft lateral wing west side, corner lot two facades street, front gable engaged tower four corner spires + four shorter spires above centre each facade (Salt Lake Temple-like), large Gothic windows between stepped buttresses, pinnacles front corner buttresses 45-degree. Photos p.1 viewed (south facade, tower right/east).

## Match decision

Point-in-footprint, score 90.0, margin 89.9; accepted.
Anchor = footprint ring vertex-mean (-111.83584065000001, 41.724315616666665),
never the NRHP point [-111.83586580699995, 41.72422999100007]. Footprint 877.7 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 10.5 m, total 22.0 m. Chapel eave 10.5/ridge 15.5 tower spires 22.0 from photo; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Chapel shrunk to documented 45ft width (V .08-.92 to .216-.784 of trace; 114ft length kept) with west lateral wing retained north, corner spires enlarged, two facade spires added (four facade/corner spire rhythm), stepped buttresses, large Gothic windows.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [45.6, 23.6, 19.8] m, ymax 23.6 m,
2056 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 79002489 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 (south facade) + Section 7. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Model bbox 45.6x22.7 m vs documented chapel 45x114 ft (13.7x34.7 m) — footprint/model oversize or merged with lateral wing; tower spires token cones.
footprintProblem: too-big
Fix instructions: Reconcile footprint vs 45x114 ft chapel + west lateral wing, shrink/segment accordingly; four corner spires + four facade spires, stepped buttresses, large Gothic windows.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 1328 -> stage2 1630 -> stage3 1838 (monotonic detail add, no stage-4 geometry change by judge). Bbox [45.6, 22.6, 22.7] m (x/y/z), ymax 22.6 m. Palette wall/roof/trim/accent = [[0.78, 0.68, 0.5], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Model bbox 45.6x19.8 m remains oversize versus documented chapel 45x114 ft (13.7x34.7 m) plus lateral wing.
footprintProblem: too-big
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 1838 -> stage5 2056; bbox [45.6, 23.6, 19.8] m (x/y/z), ymax 23.6 m; palette [[0.78, 0.68, 0.5], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Corner/facade spires, stepped buttresses and large Gothic windows improved and cream palette fits, but footprint/model scale is still too big.
