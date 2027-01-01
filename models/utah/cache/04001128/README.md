---
nrhp_ref: 04001128
name: Morrison, Hattie Merrill, Farmstead
state: utah
county: cache
city: Richmond
address: 1367 S. State St.
gers_id: e5a97fd4-3721-4996-a70a-58cf1d8afebf
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.81035765
lat: 41.89658495
eave_height_m: 4.8
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001128.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001128.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001128
anchor:
  lon: -111.81035765
  lat: 41.89658495
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000001f80796ddbf35bc00cd58338c5f24440e2726149def35bc07743bf5bc5f24440ffe7305fdef35bc0ea80da5ec1f244403cf54883dbf35bc07f129f3bc1f244401f80796ddbf35bc00cd58338c5f24440
  bbox:
  - -111.8104475
  - 41.896522
  - -111.8102678
  - 41.8966479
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

# 04001128 — Morrison, Hattie Merrill, Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

c.1898 1.5-story brick Victorian Eclectic central-block-with-projecting-bays farmhouse, stone foundation, segmental window hoods woven brickwork, brick painted red details light grey, entry faces south with porch square posts wood deck, enclosed porch c.1915 almost full width rear east clapboard, north elevation blank, fish-scale gable trim. Photos p.1 viewed (south/west, wrap porch). Outbuildings not modelled.

## Match decision

Nearest candidate 14.4 m, score 25.6 (<34), margin 8.9; <=25 m rule, address geocode at footprint centre + size convergence; identity held.
Anchor = footprint ring vertex-mean (-111.81035765, 41.89658495),
never the NRHP point [-111.81014162799994, 41.89653506600007]. Footprint 194.7 m2,
dist 14.4 m, score 25.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.8 m, total 8.0 m. 1.5-story; eave 4.8/ridge 8.0 from photo; Overture h 5.52.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Central-block-with-projecting-bays form restored: two projecting south bays with hip caps, gabled central block, square south porch posts, rear enclosed porch shown in trim clapboard overlay, fish-scale gable disc, stone foundation band; north elevation left blank.

Could not fix: Identity still held; cache does not prove identity.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [14.3, 8.6, 15.0] m, ymax 8.6 m,
1130 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 04001128 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 + Section 7; identity-held. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 2/3/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: Identity held; main roof reads as a plain hip, losing central-block-with-projecting-bays form and wrap porch (flat awning); north blank elevation and rear enclosed porch not distinguished.
footprintProblem: unsure-match
Fix instructions: Confirm identity first; then projecting bays, gabled central block, south entry porch on square posts, rear clapboard enclosed porch, fish-scale gable trim.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 162 -> stage2 584 -> stage3 756 (monotonic detail add, no stage-4 geometry change by judge). Bbox [14.3, 8.6, 15.0] m (x/y/z), ymax 8.6 m. Palette wall/roof/trim/accent = [[0.55, 0.32, 0.24], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Identity held; cache does not prove this footprint is the farmhouse.
footprintProblem: unsure-match
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 756 -> stage5 1130; bbox [14.3, 8.6, 15.0] m (x/y/z), ymax 8.6 m; palette [[0.55, 0.32, 0.24], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Projecting south bays, square porch posts, rear enclosed porch in trim and blank north elevation improved, but identity-held models stay HELD.
