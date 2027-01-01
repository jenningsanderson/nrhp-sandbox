---
nrhp_ref: 1049171
name: Hendricks, Layfayette and Elizabeth W., HOuse
state: utah
county: cache
city: Richmond
address: 109 S. State St.
gers_id: ebfafec1-b7bd-4520-8f25-b360213d5260
overture_version: 2
status: finished
held_reason: null
lon: -111.80834348333333
lat: 41.92023038333333
eave_height_m: 4.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04001123.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04001123.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04001123
anchor:
  lon: -111.80834348333333
  lat: 41.92023038333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d6e3bed5baf35bc0a3d75537cdf54440166e5402bdf35bc0e498d134cdf54440228f3b00bdf35bc03a330bfec8f5444064e025ddbbf35bc0cff2e1fec8f544409a80badcbbf35bc09422e81ec8f54440e204a6d3baf35bc028e2be1fc8f54440d6e3bed5baf35bc0a3d75537cdf54440
  bbox:
  - -111.8084112
  - 41.9201697
  - -111.808278
  - 41.9203252
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 3.0
  - 4.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 04001123 — Hendricks, Layfayette and Elizabeth W., HOuse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

1.5-story frame drop-sided cross-wing house, steeply pitched intersecting gable roofs wood shingles, original north facade symmetrical door flanked windows with full-width enclosed porch, current west facade small entrance porch centre at wing intersection steep gable above square posts, tripartite windows, enclosed south porch, one central brick chimney, wide raking cornice. Photos p.1 viewed (west facade).

## Match decision

Score 39.3, dist 0.7 m, margin 15.4; accepted.
Anchor = footprint ring vertex-mean (-111.80834348333333, 41.92023038333333),
never the NRHP point [-111.80827186299996, 41.92032592900006]. Footprint 171.7 m2,
dist 0.7 m, score 39.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: clapboard wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.4 m, total 8.4 m. 1.5-story steep gables; eave 4.4/ridge 8.4 from photo; Overture h 4.90.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Judge reviews

# JUDGE — 04001123 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 (west facade) + Section 7. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 4/3/3/4/4 = 3.60
Verdict: PASS
Largest discrepancy: Enclosed north porch and tripartite windows only weakly readable; openings sparse on side elevations.
footprintProblem: none
Fix instructions: Strengthen enclosed full-width north porch, tripartite windows, wide raking cornice; keep cross-wing steep gables and central chimney.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 152 -> stage2 494 -> stage3 602 (monotonic detail add, no stage-4 geometry change by judge). Bbox [11.5, 8.9, 16.2] m (x/y/z), ymax 8.9 m. Palette wall/roof/trim/accent = [[0.88, 0.86, 0.8], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.
