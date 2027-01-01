---
nrhp_ref: 79002490
name: Howell-Theurer House
state: utah
county: cache
city: Wellsville
address: 30 S. 100 East
gers_id: 5285833d-8337-46ea-8b65-938146621b01
overture_version: 1
status: finished
held_reason: null
lon: -111.93122529
lat: 41.63796719
eave_height_m: 7.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002490.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002490.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002490
anchor:
  lon: -111.93122529
  lat: 41.63796719
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b00000012d66b1f97fb5bc0d2408754acd14440289600a19afb5bc007f82466acd144403ad3dfa69afb5bc0792f08f6a9d14440d527147d99fb5bc068f228f0a9d144406ae7ea7d99fb5bc0f11deb98a9d14440872b0c369afb5bc0441c469ca9d1444058a76f3e9afb5bc058ad4cf8a5d144409a29087998fb5bc0f37112efa5d1444071aa5a7798fb5bc0ab9102b0a6d14440956f6c2c97fb5bc004954ca9a6d1444012d66b1f97fb5bc0d2408754acd14440
  bbox:
  - -111.9313142
  - 41.6378764
  - -111.9310988
  - 41.6380737
publishable: true
footprint_problem: merged
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 79002490 — Howell-Theurer House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

Two-story double-depth I-form house uncoursed Cache Valley grey sandstone, cream rusticated quoins corners, dentilled frieze spindled brackets front cornice, five-opening west facade two parlors central hall, second-floor door above entrance, plain shallow-pitched gable roof, plain front porch shallow gable added, 8x18 ft screened porch rear 1920s, faces west town square. Photos p.1 viewed (west front + south). Trace merged east/north; stone house modelled in west portion, remainder not filled.

## Match decision

Score 35.6, dist 4.4 m, margin 2.2 over candidate 1; address geocode at north edge of candidate 0, size/orientation convergence; accepted with merged-trace flag.
Anchor = footprint ring vertex-mean (-111.93122529, 41.63796719),
never the NRHP point [-111.93116271399998, 41.63784102100004]. Footprint 334.7 m2,
dist 4.4 m, score 35.6, sources ['OpenStreetMap'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: ashlar wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.4 m, total 10.2 m. 2-story I-form; eave 7.4/ridge 10.2 from photo; no Overture height.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Judge reviews

# JUDGE — 79002490 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 (west+south) + Section 7. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Merged trace east/north; screened rear porch box and plain front porch simplified, dentilled frieze/spindled brackets absent.
footprintProblem: merged
Fix instructions: Keep stone house in west trace portion, add dentilled frieze/brackets, cream rusticated quoins, second-floor door above entrance; label merged remainder.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 288 -> stage2 758 -> stage3 1038 (monotonic detail add, no stage-4 geometry change by judge). Bbox [15.2, 11.0, 20.8] m (x/y/z), ymax 11.0 m. Palette wall/roof/trim/accent = [[0.56, 0.53, 0.47], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.
