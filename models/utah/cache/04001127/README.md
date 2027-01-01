---
nrhp_ref: 1049175
name: Merrill, Louis Edgar and Clara H., House
state: utah
county: cache
city: Richmond
address: 244 W. Main St.
gers_id: 862640b1-d7bd-4c62-b5ec-454a680017fb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.8155613875
lat: 41.923004
eave_height_m: 3.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001127.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001127.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001127
anchor:
  lon: -111.8155613875
  lat: 41.923004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000ed5bf7a031f45bc033e83a4327f64440c8d864e833f45bc027de5c5727f64440270fb0fb33f45bc08ffd2c9622f64440abb184b531f45bc09b070b8222f644403a5563ae31f45bc08820185124f644400a5e995c31f45bc0cae1934e24f64440f920ba5631f45bc03a2174d025f64440fe98d6a631f45bc0f95ff8d225f64440ed5bf7a031f45bc033e83a4327f64440
  bbox:
  - -111.8156728
  - 41.9229281
  - -111.8155114
  - 41.9230756
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001127 — Merrill, Louis Edgar and Clara H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1921 one-story brick Arts & Crafts/Prairie bungalow, rectangular footprint front porch under south end of simple gable roof, smaller enclosed porch projecting east, dark purplish-red brick base + half-height porch walls with concrete coping, sulfur-yellow brick walls, square porch columns, stucco gable ends faux half-timbering, exposed rafter tails/purlins, leaded-glass gable window, seamed metal roof, 1,251 sq ft main floor. Photos p.1 viewed (south facade).

## Match decision

Point-in-footprint, score 90.0, margin 75.9; accepted.
Anchor = footprint ring vertex-mean (-111.8155613875, 41.923004),
never the NRHP point [-111.81554140699996, 41.92297649900007]. Footprint 192.8 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 3.8 m, total 6.8 m. 1-story bungalow; eave 3.8/ridge 6.8 from photo; Overture h 3.49 ML low.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Porch integrated under south end of gable (shed porch roof replaced by gable extension), roof pitch lowered (ridge 6.2m), sulfur-yellow wall vs dark purplish-red roof-mat base/porch half-walls with concrete coping, square columns, stucco faux-half-timbered south gable with leaded trim window, rafter-tail brackets.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [13.0, 7.4, 17.1] m, ymax 7.4 m,
1166 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 04001127 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 (south facade) + Section 7. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 3/3/2/3/4 = 3.00
Verdict: HELD
Largest discrepancy: Porch is a separate shed instead of under south end of gable; stucco faux-half-timbered gable, dark purplish-red base/porch walls and sulfur-yellow walls collapsed to one tan; roof too steep/tall.
footprintProblem: none
Fix instructions: Integrate porch under gable, half-timber stucco gable with leaded window, two-tone brick base/walls, square columns, exposed rafter tails; lower roof pitch.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 132 -> stage2 522 -> stage3 698 (monotonic detail add, no stage-4 geometry change by judge). Bbox [13.0, 7.4, 17.1] m (x/y/z), ymax 7.4 m. Palette wall/roof/trim/accent = [[0.72, 0.58, 0.38], [0.45, 0.45, 0.46], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Stucco faux-half-timbered gable and leaded gable window remain weak, and the maroon roof dominates the sulfur-yellow/dark-red two-tone walls.
footprintProblem: none
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 698 -> stage5 1166; bbox [13.0, 7.4, 17.1] m (x/y/z), ymax 7.4 m; palette [[0.82, 0.68, 0.32], [0.42, 0.24, 0.26], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Porch under the south gable, dark base/porch half-walls and square columns improved; gable identity detail is under-modelled.
