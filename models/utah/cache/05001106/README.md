---
nrhp_ref: 1311302
name: McMurdie--White Farmstead
state: utah
county: cache
city: Paradise
address: 395 W. 9000 S.
gers_id: 00687788-9c0d-4776-98be-c53b1174c785
overture_version: 5
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.84696153
lat: 41.56993831
eave_height_m: 7.5
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001106.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001106.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001106
anchor:
  lon: -111.84696153
  lat: 41.56993831
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000574e31bd33f65bc08621cdb3edc84440e29f08982ff65bc0929b3cc0eec844401de32fd230f65bc01bfe8980f9c844401a13077536f65bc0b7f6990ef8c84440c7b8872936f65bc0dc341191f5c84440ea74c53137f65bc05956f54df5c844401fd03efb36f65bc0f5c4ce6ff3c844405088258a35f65bc0b99278d4f3c844403e1d346035f65bc05abe897cf2c844401545fe4f34f65bc0dd9ca5bff2c84440574e31bd33f65bc08621cdb3edc84440
  bbox:
  - -111.8471188
  - 41.5697541
  - -111.8466549
  - 41.5701142
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001106 — McMurdie--White Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

Farmstead with 16 contributing buildings: creamery 1895 measures 34x90 ft simple gable ridgeline N-S stone foundation, concrete garage 34x40 ft attached south end, dairy (upper) barn + silo, frame house non-contributing remodelled. Photos p.1 viewed (dairy barn gable + silo right). Merged 959 m2 trace not filled; creamery + barn + silo masses modelled within trace, identity held (multi-resource).

## Match decision

Score 55.4, dist 14.6 m, polygon-overlap 1.00, margin 25.4; accepted as farmstead cluster trace, identity held, merged-trace flag.
Anchor = footprint ring vertex-mean (-111.84696153, 41.56993831),
never the NRHP point [-111.84668339163137, 41.56964948748812]. Footprint 958.6 m2,
dist 14.6 m, score 55.4, sources ['Esri Community Maps', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.5 m, total 11.0 m. Barn eave 7.5/ridge 11.0, silo 12.5 from photo; Overture h 3.88 ML low for merged trace.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Creamery shrunk to 34x90ft N-S, concrete garage shown in trim with large door, dairy barn given large door, hayloft/windows rows and raised gambrel-like upper roof, silo raised to full height (13.6m + cap 15.2m) with bands.

Could not fix: Identity held, merged 959m2 farmstead trace; 16 contributing buildings not resolved/omitted resources labelled here only.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [34.7, 15.2, 34.5] m, ymax 15.2 m,
1742 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 05001106 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 (barn+silo) + Section 7; identity-held multi-resource. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 3/2/3/3/2 = 2.60
Verdict: HELD
Largest discrepancy: Identity held, merged 959 m2 farmstead trace: creamery/barn/silo masses are generic, silo short, dairy barn gable/openings weak; 16 contributing buildings not resolved.
footprintProblem: merged
Fix instructions: Confirm which resources the trace contains; then model creamery 34x90 ft N-S gable + concrete garage, dairy barn and full-height silo with documented openings, label omitted resources.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 702 -> stage2 1158 -> stage3 1270 (monotonic detail add, no stage-4 geometry change by judge). Bbox [34.5, 12.5, 36.5] m (x/y/z), ymax 12.5 m. Palette wall/roof/trim/accent = [[0.46, 0.35, 0.25], [0.45, 0.45, 0.46], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity held on a merged 959 m2 farmstead trace; creamery/barn/silo masses remain generic and 16 contributing buildings are unresolved.
footprintProblem: merged
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 1270 -> stage5 1742; bbox [34.7, 15.2, 34.5] m (x/y/z), ymax 15.2 m; palette [[0.46, 0.35, 0.25], [0.45, 0.45, 0.46], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Silo height/bands, barn doors/hayloft and creamery/garage separation improved, but multi-resource identity is unproven.
