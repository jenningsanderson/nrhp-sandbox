---
nrhp_ref: 82003246
name: St. Marks P. E. Church
state: nevada
county: nye
city: Tonopah
address: 210 University Ave.
gers_id: 4601641f-9f94-4c3a-9dab-ca170a977f90
overture_version: 2
status: finished
held_reason: null
lon: -117.231440725
lat: 38.0652657
eave_height_m: 6.5
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003246.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003246.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003246
anchor:
  lon: -117.231440725
  lat: 38.0652657
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000c0ed64cbcd4e5dc04ea555e35b0843407e54c37ecf4e5dc0e2444f255e084340592d550ed24e5dc0a367695d59084340d1668b5ad04e5dc00fc86f1b57084340c0ed64cbcd4e5dc04ea555e35b084340
  bbox:
  - -117.2315708
  - 38.0651583
  - -117.2313107
  - 38.0653731
publishable: true
footprint_problem: reassigned-assumptive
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
  sculptor_agent: eddf4bbf-d2d8-447a-b294-ab5df05e279a
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003246 — St. Marks P. E. Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

1907 single-story stone full basement sloping site 33x60ft stands 40ft high, random ashlar/rough foundation, steep gabled roof two parallel sections bellcast eaves asphalt (orig wood) shingles, Victorian/Gothic eaves/gables/windows/entry, gabled entry overhang Gothic arches in heavy-timber matrix collar-beam/king-post trim diagonal braces/purlins, crosses on entry+main gables, Gothic front windows stone sills/radiating voussoirs, flat-arch side/foundation windows, Gothic double-door tracery entry, belt course, capped stone chimneys both slopes, west bell timber frame (survey+photo front facing NE viewed).

## Match decision

REASSIGNED by size: nearest 100m2 too small; chosen 252m2 21.2x11.9m at 24.7m vs documented 18.3x10.1m/184m2+basement.
Anchor = footprint ring vertex-mean (-117.231440725, 38.0652657),
never the NRHP point [-117.23185170699998, 38.06524548300007]. Footprint 252.2 m2,
dist 24.7 m, score 15.3, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (see tranche report for skips/shared-point splits).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 6.5 m, total 12.2 m. Documented total 40ft=12.2m; eave inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 82003246 St. Marks P. E. Church

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4b, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/4/3/4/3 = 3.60
Verdict: PASS
Largest discrepancy: Gabled entry overhang heavy-timber Gothic matrix posts dangle and west bell timber frame is absent; footprint 252 m2 exceeds documented 184 m2.
footprintProblem: reassigned-assumptive

## Assessment
Steep gabled roof, Gothic side windows, belt course, crosses and stone palette match survey photo.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Ground entry posts with collar-beam/king-post trim, add bell frame, verify oversize trace.
