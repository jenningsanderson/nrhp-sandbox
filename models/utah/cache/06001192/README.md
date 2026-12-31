---
nrhp_ref: 06001192
name: Hatch's Camp
state: utah
county: cache
city: Cache National Forest
address: 8.3 mi. E from mouth of Logan Canyon
gers_id: 88703c24-cc32-4ff4-b089-001e79a85dfc
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.6499455
lat: 41.775556225
eave_height_m: 4.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06001192.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06001192.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06001192
anchor:
  lon: -111.6499455
  lat: 41.775556225
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000006b7af596e95bc0e294b9f946e344402f8a1ef898e95bc02e5adb6f48e3444058ec8a749ae95bc0e3a029e043e3444029cde67198e95bc02b9bde6a42e34440006b7af596e95bc0e294b9f946e34440
  bbox:
  - -111.6500522
  - 41.7754644
  - -111.6498388
  - 41.7756481
publishable: false
footprint_problem: unsure-match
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

# 06001192 — Hatch's Camp

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

Camp complex 21 buildings; largest footprint taken as Odium Cabin/Main Lodge c.1929: 1.5-story stone and wood National Park Rustic, roughly 40 ft square projecting wing east board-and-batten brown, stone foundation/piers screened porch wraps three sides oversized notched timber brackets, six-over-six windows, massive stone fireplace. Photos p.1 viewed (stone piers, screened porch, dormers). Identity held: multi-resource camp, which building the trace is is assumptive.

## Match decision

Score 36.6, dist 3.4 m, margin 36.6, nearest by far; size convergence with main lodge; identity held (multi-resource).
Anchor = footprint ring vertex-mean (-111.6499455, 41.775556225),
never the NRHP point [-111.65002864599995, 41.77560168800005]. Footprint 193.8 m2,
dist 3.4 m, score 36.6, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stone wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.6 m, total 8.6 m. 1.5-story lodge; eave 4.6/ridge 8.6 from photo; Overture h 5.87.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Stone foundation/piers and timber porch posts, screened porch extended to third (east) side with accent screen panels, notched-bracket row under eaves, external stone fireplace mass, board-and-batten strips on brown wing; dormers kept.

Could not fix: Identity held (21-building camp, largest trace assumed main lodge); cache does not prove identity.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [16.3, 9.8, 18.9] m, ymax 9.8 m,
1808 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 06001192 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 + Section 7; identity-held. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 3/3/2/2/2 = 2.40
Verdict: HELD
Largest discrepancy: Identity held (21-building camp, largest trace assumed main lodge); stone-and-wood rustic lodge reads as grey hipped block, screened porch wrapping three sides and stone piers/brackets absent.
footprintProblem: unsure-match
Fix instructions: Confirm building identity first; then board-and-batten brown wing, stone foundation/piers, three-side screened porch, notched timber brackets, dormers, stone fireplace mass.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 160 -> stage2 1010 -> stage3 1130 (monotonic detail add, no stage-4 geometry change by judge). Bbox [16.3, 9.6, 18.9] m (x/y/z), ymax 9.6 m. Palette wall/roof/trim/accent = [[0.56, 0.53, 0.47], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: Identity held: 21-building camp with largest trace assumed to be the main lodge; bbox 16.3x18.9 m is large versus ~40 ft square plus wing.
footprintProblem: unsure-match
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 1130 -> stage5 1808; bbox [16.3, 9.8, 18.9] m (x/y/z), ymax 9.8 m; palette [[0.56, 0.53, 0.47], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Screened porch on three sides, stone piers, bracket row, fireplace mass and dormers improved, but which building this is remains assumptive.
