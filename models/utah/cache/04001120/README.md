---
nrhp_ref: 1049168
name: Burnham, James and Amy, Farmstead
state: utah
county: cache
city: Richmond
address: 533 S. State St.
gers_id: e3c815de-d3a7-4750-b7c0-5a7e477739f8
overture_version: 5
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.80823821666667
lat: 41.912828516666664
eave_height_m: 4.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001120.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001120.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001120
anchor:
  lon: -111.80823821666667
  lat: 41.912828516666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000003cf482f4b9f35bc03e4970d9d7f444400654eef4b9f35bc0912d2691d8f444409492d4f8bbf35bc026edfc91d8f444409492d4f8bbf35bc02d12c946d6f44440bfc1cd98b8f35bc02d12c946d6f44440bfc1cd98b8f35bc03e4970d9d7f444403cf482f4b9f35bc03e4970d9d7f44440
  bbox:
  - -111.8083479
  - 41.9127892
  - -111.8081419
  - 41.9128592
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

# 04001120 — Burnham, James and Amy, Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

c.1895 1.5-story Victorian Eclectic brick cross-wing farmhouse, facade west dominated by oriel window on corbelled brackets with leaded transom + hipped roof, narrow window in gable apex, sandstone quoins, porch on south wing hipped roof square columns, two dormers north one south, brick chimney centre roof, rear frame addition east. Photos p.1 viewed (west/south). Farmstead outbuildings not modelled (matched house only).

## Match decision

Score 36.9, dist 3.1 m, margin 9.1; L-shaped trace east of State St with west facade; accepted. East rectangular candidate rejected as outbuilding.
Anchor = footprint ring vertex-mean (-111.80823821666667, 41.912828516666664),
never the NRHP point [-111.80817637899997, 41.91276098700007]. Footprint 115.3 m2,
dist 3.1 m, score 36.9, sources ['Esri Community Maps'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.8 m, total 8.2 m. 1.5-story crosswing; eave 4.8/ridge 8.2 from photo; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

West oriel rebuilt full-scale (2.6m wide, projecting 1.25m, corbel brackets, leaded trim transom, hipped cap to 5.95m), sandstone quoins at corners, square south-porch columns, dormers enlarged (2N/1S kept), accent water-table band for two-tone brick.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [17.9, 8.8, 8.4] m, ymax 8.8 m,
1162 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 04001120 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 + Section 7; outbuildings correctly omitted. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 3/3/2/3/3 = 2.80
Verdict: HELD
Largest discrepancy: Oriel window on corbelled brackets with leaded transom/hipped roof — the west facade feature — is not readable; south porch and dormer pattern token, single red-brick palette.
footprintProblem: none
Fix instructions: Model projecting oriel with brackets/hip cap centre-west, sandstone quoins, south porch on square columns, dormers 2 north/1 south; verify brick colour vs photo.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 128 -> stage2 584 -> stage3 736 (monotonic detail add, no stage-4 geometry change by judge). Bbox [17.1, 8.8, 8.4] m (x/y/z), ymax 8.8 m. Palette wall/roof/trim/accent = [[0.55, 0.32, 0.24], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: West oriel with brackets/hip cap and sandstone quoins are now present but small; long cross-wing mass, south porch and dormer pattern remain token.
footprintProblem: none
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 736 -> stage5 1162; bbox [17.9, 8.8, 8.4] m (x/y/z), ymax 8.8 m; palette [[0.55, 0.32, 0.24], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Brick palette and cross-wing form are plausible; defining oriel does not dominate the west facade as documented.
