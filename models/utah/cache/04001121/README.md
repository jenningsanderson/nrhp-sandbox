---
nrhp_ref: 1049169
name: Christensen, Carl F. and Sophia, House
state: utah
county: cache
city: Richmond
address: 208 North 200 East
gers_id: d2f98697-4007-41db-ad79-4c2672ac64b3
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.80258655
lat: 41.92696415
eave_height_m: 3.4
total_height_m: 5.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001121.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001121.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001121
anchor:
  lon: -111.80258655
  lat: 41.92696415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000486fb88f5cf35bc03f79b361a8f64440e8a562635ef35bc0b01af09ea8f6444088cb3b985ef35bc040571124a5f64440e89491c45cf35bc0cfb5d4e6a4f64440486fb88f5cf35bc03f79b361a8f64440
  bbox:
  - -111.8026486
  - 41.9269074
  - -111.8025245
  - 41.9270209
publishable: false
footprint_problem: unsure-match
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

# 04001121 — Christensen, Carl F. and Sophia, House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

One-story frame house built 1880s-1910, single-cell SW portion with central door flanked by paired 2/2 windows, projecting wing north, ridge parallel 200 East, porch hipped roof lathe-turned posts SE corner, diamond window upper south gable, lean-tos + concrete root cellar rear east, drop siding. Photos p.1 viewed (west facade, porch right/south).

## Match decision

Nearest candidate 22.0 m, score 18.0, margin 9.8; <=25 m rule with address geocode adjacent west and 1-story size convergence; accepted, identity held (score below bar).
Anchor = footprint ring vertex-mean (-111.80258655, 41.92696415),
never the NRHP point [-111.80232609399997, 41.927032592000046]. Footprint 109.3 m2,
dist 22.0 m, score 18.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.4 m, total 5.6 m. 1-story; eave 3.4/ridge 5.6 from photo; Overture h 3.40.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Gable roof steepened (ridge 6.3m, ridge N-S parallel 200 East) with wide eaves band, diamond/disc south-gable window enlarged in trim, SE/SW porch posts thickened as turned posts with capitals, paired windows flanking door added.

Could not fix: Identity still held (score 18, 22m); cache does not prove identity.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [11.3, 6.3, 12.4] m, ymax 6.3 m,
958 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 04001121 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 + Section 7; identity-held, cache does not prove identity. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Identity held (score 18, 22 m); roof reads hipped rather than gable ridge parallel to 200 East, SE porch/diamond gable window token.
footprintProblem: unsure-match
Fix instructions: Confirm identity first; then gable roof, central door flanked by paired 2/2 windows, hipped porch on turned posts at SE, diamond window in south gable.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 136 -> stage2 536 -> stage3 652 (monotonic detail add, no stage-4 geometry change by judge). Bbox [11.3, 6.2, 12.4] m (x/y/z), ymax 6.2 m. Palette wall/roof/trim/accent = [[0.72, 0.68, 0.6], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Identity held (score 18, 22 m in prior match); cache does not prove this footprint is the house.
footprintProblem: unsure-match
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 652 -> stage5 958; bbox [11.3, 6.3, 12.4] m (x/y/z), ymax 6.3 m; palette [[0.72, 0.68, 0.6], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Gable ridge, SE porch posts and diamond gable window improved at az0/az180, but identity-held models stay HELD.
