---
nrhp_ref: 05001038
name: Sigma Chi Fraternity House
state: utah
county: cache
city: Logan
address: 705 North 800 East
gers_id: 17c45b06-51d8-4693-8949-93e97cc2cd69
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.81455375
lat: 41.74855865
eave_height_m: 3.9
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001038.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001038.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001038
anchor:
  lon: -111.81455375
  lat: 41.74855865
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d8593edc1ff45bc0179aeb34d2df44402ff2576d23f45bc05356783cd2df4440ee30dc6f23f45bc037493d55cfdf44409698c2de1ff45bc0fb8cb04dcfdf4440d8593edc1ff45bc0179aeb34d2df4440
  bbox:
  - -111.8146629
  - 41.7485139
  - -111.8144446
  - 41.7486034
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05001038 — Sigma Chi Fraternity House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1940 one-to-two-story Ranch/Minimal Traditional red-brick fraternity house, roughly L-shaped, series interconnecting simple gables asphalt shingles, main entrance with circular stained-glass window north of it, large divided picture windows flanking entrance + projecting wing, plain frieze, gable trim siding. Photos p.1 viewed (long facade, gable wing right). Trace is rectangular E-W; L modelled as main bar + projecting gable wing at east end (orientation inference labelled).

## Match decision

Score 39.0, dist 1.0 m, margin 12.0; accepted.
Anchor = footprint ring vertex-mean (-111.81455375, 41.74855865),
never the NRHP point [-111.81453269699995, 41.74861185100008]. Footprint 177.1 m2,
dist 1.0 m, score 39.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.9 m, total 6.2 m. 1-story east / 2-story west slope; eave 3.9/ridge 6.2 from photo; Overture h 5.80.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Lowered to Ranch/Minimal Traditional profile: eaves 3.9/4.1 to 3.2/3.4m, ridges 6.0/6.4 to 4.7/5.0m with wider eaves, wide divided picture windows (2.7m) flanking entrance, circular stained-glass window enlarged to 1.3m beside entrance, plain frieze band.

Could not fix: L orientation remains labelled inference.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [18.0, 5.6, 10.8] m, ymax 5.6 m,
696 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 05001038 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 + Section 7. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 2/2/2/4/3 = 2.60
Verdict: HELD
Largest discrepancy: Low one-to-two-story Ranch/Minimal Traditional massing modelled as tall steep-gabled volumes; large divided picture windows flanking entrance become vertical slits, circular stained-glass window token.
footprintProblem: none
Fix instructions: Lower eaves/roof pitch to ranch profile, interconnecting simple gables, wide divided picture windows, circular window beside entrance; verify L orientation (labelled inference).
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 168 -> stage2 436 -> stage3 548 (monotonic detail add, no stage-4 geometry change by judge). Bbox [17.7, 6.9, 10.7] m (x/y/z), ymax 6.9 m. Palette wall/roof/trim/accent = [[0.55, 0.32, 0.24], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/3/4/3 = 3.20
Verdict: HELD
Largest discrepancy: Circular stained-glass window remains token and the L-wing roof reads oddly at az180; L orientation is labelled inference.
footprintProblem: none
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 548 -> stage5 696; bbox [18.0, 5.6, 10.8] m (x/y/z), ymax 5.6 m; palette [[0.55, 0.32, 0.24], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Lowered Ranch profile, wide divided picture windows and red-brick palette now fit the photo better.
