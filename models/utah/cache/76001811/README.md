---
nrhp_ref: 76001811
name: Eccles, David, House
state: utah
county: cache
city: Logan
address: 250 W. Center St.
gers_id: d7877af2-20e5-4185-8879-125af639f847
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.84150495
lat: 41.731143525
eave_height_m: 10.5
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001811.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001811.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001811
anchor:
  lon: -111.84150495
  lat: 41.731143525
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cc9e5fefd9f55bc04cce3fb099dd4440a760e86cdcf55bc07048febb99dd44403c37c87fdcf55bc02020048992dd444061753f02daf55bc068e66e7c92dd4440cc9e5fefd9f55bc04cce3fb099dd4440
  bbox:
  - -111.8415832
  - 41.7310329
  - -111.8414267
  - 41.7312541
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 76001811 — Eccles, David, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1907 three-story 24-room brick mansion white stone trim cut coursed stone foundation, front facade two round towers/turrets at front corners shingled upper bell-shaped cupolas, massive hip roof several dormers classical facades, Neo-Classical Revival porch wraps two sides front Ionic columns entablature pediment foliated D.E. inscription, sprawling rectangular plan two wings two bay windows, quoins brackets dentils cornice, leaded cut-glass windows. Photos p.1 viewed (front/west from NW; front taken as north).

## Match decision

Named candidate 'David Eccles House', score 49.7, dist 7.0 m, margin 36.7; accepted.
Anchor = footprint ring vertex-mean (-111.84150495, 41.731143525),
never the NRHP point [-111.84136602899997, 41.73112513900003]. Footprint 306.8 m2,
dist 7.0 m, score 49.7, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name David Eccles House. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 10.5 m, total 16.5 m. 3-story mansion; eave 10.5/ridge 15.0 turret bells 16.5 from photo; Overture h 6.14 ML low.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Plain turret cones replaced by shingled bell-shaped cupolas (stacked roof-mat drums, cone cap, finial, trim collar), two-side Ionic porch at full scale (north extended, west deepened from 0.9m to ~2.8m, Ionic columns/capitals/entablature, centre pediment), east bay window, dormers enlarged, white quoins/dentils.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [16.8, 18.4, 23.8] m, ymax 18.4 m,
3420 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 76001811 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 (front) + Section 7. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Front round turrets capped with plain cones instead of shingled bell-shaped cupolas; wrap porch with Ionic columns/entablature/pediment reduced to flat awnings, bay windows weak.
footprintProblem: none
Fix instructions: Bell-shaped shingled turret cupolas, two-side Ionic porch with pediment, bay windows, dormers in massive hip roof, white stone trim/quoins/dentils.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 430 -> stage2 1624 -> stage3 1856 (monotonic detail add, no stage-4 geometry change by judge). Bbox [16.3, 16.5, 23.4] m (x/y/z), ymax 16.5 m. Palette wall/roof/trim/accent = [[0.55, 0.32, 0.24], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Red-brick mass (ymax 18.4 m) reads heavier/darker than the light mansion in the photo; dormers, quoins and dentils remain weak.
footprintProblem: none
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 1856 -> stage5 3420; bbox [16.8, 18.4, 23.8] m (x/y/z), ymax 18.4 m; palette [[0.55, 0.32, 0.24], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Bell-shaped turret cupolas and two-side Ionic porch with pediment now read at az90/az180; overall proportion/materials still off.
