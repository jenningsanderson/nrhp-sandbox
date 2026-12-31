---
nrhp_ref: 1049174
name: Knapp, Morgan A. and Clarissa R., House
state: utah
county: cache
city: Richmond
address: 106 South 100 East
gers_id: ffda9d71-9ee6-4ea7-8f06-ea6b125ab415
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.80628905
lat: 41.920246625000004
eave_height_m: 3.9
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001126.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001126.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001126
anchor:
  lon: -111.80628905
  lat: 41.920246625000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000be8cbd7298f35bc092fcd2eccbf54440fecbfff59bf35bc074e3271fccf54440fee208089cf35bc05704ff5bc9f54440bea3c68498f35bc0e15dd328c9f54440be8cbd7298f35bc092fcd2eccbf54440
  bbox:
  - -111.8063984
  - 41.9202014
  - -111.8061797
  - 41.9202918
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.6, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001126 — Knapp, Morgan A. and Clarissa R., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1913-14 one-story yellow-brick Arts & Crafts bungalow, rectangular footprint front porch under east end of hipped roof, full-width porch tapered groups of four square posts on half-height brick piers, hip-roof dormer centre facade + north, exposed rafters broad eaves, heavy concrete lintels, leaded-glass windows, 1,142 sq ft main floor. Photos p.1 viewed (east facade).

## Match decision

Nearest candidate 10.4 m, score 29.6 (<34), margin 24.5; <=25 m rule, west side of 100 East with east facade + porch size convergence; identity held.
Anchor = footprint ring vertex-mean (-111.80628905, 41.920246625000004),
never the NRHP point [-111.80609905299997, 41.920161079000025]. Footprint 165.8 m2,
dist 10.4 m, score 29.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.9 m, total 6.4 m. 1-story bungalow; eave 3.9/ridge 6.4 from photo; Overture h 5.19.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Porch integrated under east end of main hipped roof (separate shed/hip porch roof removed), grouped tapered posts (4 per pier) on half-height brick piers, exposed rafter-tail brackets/broad eaves; hip dormers kept centre+north.

Could not fix: Identity still held; cache does not prove identity.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [19.1, 7.1, 9.9] m, ymax 7.1 m,
2066 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 04001126 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 (east facade) + Section 7; identity-held. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 3/3/2/4/3 = 3.00
Verdict: HELD
Largest discrepancy: Identity held; front porch is a separate shed roof instead of under the east end of the main hipped roof, posts single not tapered groups of four on brick piers, dormers gabled not hip-roofed.
footprintProblem: unsure-match
Fix instructions: Confirm identity first; then integrate porch under main hip, grouped tapered posts on half-height piers, hip dormers centre+north, exposed rafters/broad eaves.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 86 -> stage2 632 -> stage3 800 (monotonic detail add, no stage-4 geometry change by judge). Bbox [19.0, 7.1, 9.7] m (x/y/z), ymax 7.1 m. Palette wall/roof/trim/accent = [[0.72, 0.58, 0.38], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 4/3/4/4/3 = 3.60
Verdict: HELD
Largest discrepancy: Identity held; cache does not prove this footprint is the bungalow.
footprintProblem: unsure-match
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 800 -> stage5 2066; bbox [19.1, 7.1, 9.9] m (x/y/z), ymax 7.1 m; palette [[0.72, 0.58, 0.38], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Porch under the main hipped roof, grouped posts on brick piers, hip dormers and yellow brick now match the photo well, but identity-held models stay HELD despite passing scores.
