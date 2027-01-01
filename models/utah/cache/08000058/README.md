---
nrhp_ref: 08000058
name: Forster Hotel
state: utah
county: cache
city: Mendon
address: 176 N. 100 West
gers_id: d0c470f1-6602-40e1-aaae-2b8a863c47fb
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.978753925
lat: 41.711144024999996
eave_height_m: 6.8
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000058.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000058.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000058
anchor:
  lon: -111.978753925
  lat: 41.711144024999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000123b095ba2fe5bc0bc5aeecc04db44408fa1084ea2fe5bc01f7013a408db44407c6fc273a5fe5bc0fc2367bc08db4440c9682e81a5fe5bc0034f6be404db4440123b095ba2fe5bc0bc5aeecc04db4440
  bbox:
  - -111.9788516
  - 41.711084
  - -111.9786563
  - 41.7112041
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

# 08000058 — Forster Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF undigitized (PNG placeholder); text/SHPO only (see Evidence).

## Evidence

Originally 1.5-story stone central-passage house five bays central entrance ashlar quoins; 1913 shingle frame superstructure enlarged above/rear approx 25x36 ft Craftsman/bungalow, bungalow porch half-height stucco wall/piers three flattened elliptical arches, box balcony above central arch simple gable roof, intersecting hipped main roof exposed rafters, upper walls square-butt shingles white, rear chimney. Photos PDF undigitized; text only.

## Match decision

Point-in-footprint, score 90.0, margin 64.2; accepted.
Anchor = footprint ring vertex-mean (-111.978753925, 41.711144024999996),
never the NRHP point [-111.97873819299997, 41.71112216500006]. Footprint 207.0 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: stone wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.8 m, total 9.4 m. 2 levels stone+shingle; eave 6.8/ridge 9.4 inferred; Overture h 5.21. Photos undigitized.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Stage 5 fix round (UT-13, judge HELD)

Flat awning/posts replaced by stucco half-height porch wall and piers with three flattened elliptical (arch) openings in trim surrounds, box balcony above central arch with balustrade/brackets, ashlar quoins, exposed-rafter brackets; stone lower/shingled upper kept.

Could not fix: Photos undigitized; form from Section 7 text only.

Regression pass: compared against stage-3/JUDGE largest discrepancy; added
openings keep regular bay rhythm, no complexity without evidence beyond the
judge fix list. FOOTPRINTS unchanged. Verification: `python3 sculpt.py`
(no args, uv not on PATH in this VM) exits 0, writes candidate.gltf;
rounds/stage-5.gltf is a byte-identical copy of candidate (hash match
True); bbox [16.6, 9.9, 12.6] m, ymax 9.9 m,
1530 triangles; rendered with pipeline/render_gltf_png.py and
visually checked (painter bowtie window artifacts are renderer depth-sort,
not geometry). JUDGE.md/index unchanged; re-judge pending.

## Judge reviews

# JUDGE — 08000058 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Undigitized-photo inference labelled; Section 7 text is explicit on porch, so held on feature score. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 3/3/2/4/4 = 3.20
Verdict: HELD
Largest discrepancy: Undigitized photos: defining 1913 bungalow porch with three flattened elliptical arches and box balcony above central arch replaced by flat awning on posts.
footprintProblem: none
Fix instructions: Build stucco half-height porch wall/piers with three elliptical arches and box balcony; keep stone five-bay lower level, shingled upper, intersecting hips/exposed rafters.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 182 -> stage2 770 -> stage3 946 (monotonic detail add, no stage-4 geometry change by judge). Bbox [16.3, 9.9, 12.6] m (x/y/z), ymax 9.9 m. Palette wall/roof/trim/accent = [[0.56, 0.53, 0.47], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/judge/fix stage 5). Scores are massing/openings/features/materials/footprint-fit, 1-5; pass bar mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held/undigitized stay HELD unless proven.

Re-judge scores: 3/3/3/4/4 = 3.40
Verdict: HELD
Largest discrepancy: Photos PDF undigitized: proportions/openings cannot be verified against a photo.
footprintProblem: none
Regression check: candidate.gltf == rounds/stage-5.gltf (hash match: True); tris stage3 946 -> stage5 1530; bbox [16.6, 9.9, 12.6] m (x/y/z), ymax 9.9 m; palette [[0.56, 0.53, 0.47], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]]. Rendered stage-5 at az0/az90/az180 and compared with cache-ut13 photo/Section 7 (SHPO sheets where NPS undigitized); window bowtie in painter renders is a depth-sort artifact, not scored as geometry. Added detail addresses the prior largest discrepancy; no complexity-without-evidence regression beyond Largest discrepancy.
Justification: Three flattened elliptical porch arches, box balcony, ashlar quoins, stone lower/shingled upper and hipped roof follow Section 7 at az180, but undigitized stays HELD.
