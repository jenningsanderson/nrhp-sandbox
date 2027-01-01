---
nrhp_ref: 1049172
name: Hendricks, William S. and Margaret R., House
state: utah
county: cache
city: Richmond
address: 112 W. Main St.
gers_id: ef039a85-6796-48e6-9911-5911727191d2
overture_version: 2
status: finished
held_reason: null
lon: -111.81200275
lat: 41.922998449999994
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001124.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001124.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001124
anchor:
  lon: -111.81200275
  lat: 41.922998449999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003535bf50f6f35bc0d01acddb22f64440413f9d3cf6f35bc0d4f9a69f26f64440578c0464f9f35bc069e78fc426f644404b822678f9f35bc06508b60023f644403535bf50f6f35bc0d01acddb22f64440
  bbox:
  - -111.8121014
  - 41.9229388
  - -111.8119041
  - 41.9230581
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 04001124 — Hendricks, William S. and Margaret R., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1.5-story frame house 1884-1911, footprint approx 47x40 ft, faces south on Main ridge parallel street, 2/3-width porch cut out of southwest corner on slender Tuscan columns, central entrance under porch, large tripartite/picture windows south+east, dormer south elevation, red metal roof, two brick chimneys rear + off-centre ridge, drop siding. Photos p.1 viewed (south facade).

## Match decision

Point-in-footprint, score 90.0, margin 70.7; accepted.
Anchor = footprint ring vertex-mean (-111.81200275, 41.922998449999994),
never the NRHP point [-111.81192369299998, 41.92300215300003]. Footprint 202.7 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.2 m, total 7.0 m. 1.5-story; eave 4.2/ridge 7.0 from photo; Overture h 4.13.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

South dormer replaced with low shed-dormer band with three windows, SW cut-out porch columns thickened to Tuscan with capitals/entablature, tripartite south/east windows enlarged; red metal roof kept.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [15.7, 7.7, 13.4] m, ymax 7.7 m,
1220 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 04001124 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 (south facade) + Section 7. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: South dormer modelled as cross-gable bump instead of low shed dormer band; 2/3-width porch cut from SW corner on Tuscan columns weakly readable.
footprintProblem: none
Fix instructions: Replace dormer with shed dormer/window band, cut porch into SW corner with slender Tuscan columns, large tripartite south/east windows; red metal roof is correct.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 172 -> stage2 668 -> stage3 812 (monotonic detail add, no stage-4 geometry change by judge). Bbox [15.7, 7.7, 13.4] m (x/y/z), ymax 7.7 m. Palette wall/roof/trim/accent = [[0.88, 0.86, 0.8], [0.55, 0.26, 0.2], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Porch Tuscan columns and shed-dormer band are still slender/weak at some azimuths, and the red metal roof is steep.
footprintProblem: none
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 812 -> stage5 1220; bbox [15.7, 7.7, 13.4] m (x/y/z), ymax 7.7 m; palette [[0.88, 0.86, 0.8], [0.55, 0.26, 0.2], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: 47x40 ft massing, ridge parallel to street, SW cut-out porch, south dormer and tripartite windows match Section 7/photo; white siding/red roof palette is correct.
