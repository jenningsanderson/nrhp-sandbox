---
nrhp_ref: 80003891
name: Hyrum First Ward Meetinghouse
state: utah
county: cache
city: Hyrum
address: 290 S. Center St.
gers_id: f9f9b318-3df5-4c94-8a48-ac9be1da4209
overture_version: 2
status: finished
held_reason: null
lon: -111.8561685
lat: 41.628122175
eave_height_m: 8.6
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003891.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003891.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003891
anchor:
  lon: -111.8561685
  lat: 41.628122175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000004b0e8e48caf65bc0514aad9c62d04440b620a523caf65bc02928a0e469d044407aa05fa5ccf65bc0ed9925016ad044400e8e48caccf65bc080fc5bb862d044404b0e8e48caf65bc0514aad9c62d04440
  bbox:
  - -111.8562494
  - 41.6280094
  - -111.8560876
  - 41.628235
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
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

# 80003891 — Hyrum First Ward Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate). Nomination Photos PDF: viewed p.1 (see Evidence).

## Evidence

Late Gothic Revival red-brick chapel painted off-white, four-foot stone foundation, square tower southeast corner jutting three feet entries south+east arched double doors, three high arched windows south centre larger, three west two east, three smaller arched tower windows south+east circular brick design above, louvered wooden steeple atop brick tower, decorative columns between windows stone+brick, high pitched roof lower smaller pitch south end, west entrance arched. Photos p.1 viewed (south+west, tower centre).

## Match decision

Point-in-footprint, score 90.0, margin 64.5; accepted. Adjacent candidate 1 rejected (separate building east).
Anchor = footprint ring vertex-mean (-111.8561685, 41.628122175),
never the NRHP point [-111.85611143299997, 41.62806652100005]. Footprint 313.0 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche UT-13: chosen GERS
used by this model only (asserted in authoring).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 8.6 m, total 19.5 m. Tower+steeple 19.5, eave 8.6/ridge 13.6 from photo; Overture h 3.98 ML low.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos sufficient or labelled).

## Judge reviews

# JUDGE — 80003891 (UT-13 Cache County, independent judge, stage-4 gate)

Judge did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py (az0) plus extra azimuth az180; palette/bbox checked from glTF materials/accessors. Evidence: Photos p.1 (south+west) + Section 7. Cache-first (cache-ut13), no NPS fetch needed.

Scores are massing/openings/features/materials/footprint-fit, 1-5. Pass bar: mean >= 3.5, no category < 3, footprint-fit >= 3. Identity-held models stay HELD unless cache proves identity.

Final scores: 4/4/3/4/4 = 3.80
Verdict: PASS
Largest discrepancy: Louvered wooden steeple simplified to pyramid cap; circular brick design/tower arched windows small.
footprintProblem: none
Fix instructions: Louvered steeple on square SE tower, three high arched south windows (centre larger), decorative columns between windows; off-white painted brick correct.
Regression check: candidate.gltf == rounds/stage-3.gltf (hash match: True); tris stage1 594 -> stage2 1298 -> stage3 1446 (monotonic detail add, no stage-4 geometry change by judge). Bbox [13.4, 19.5, 26.2] m (x/y/z), ymax 19.5 m. Palette wall/roof/trim/accent = [[0.86, 0.83, 0.76], [0.32, 0.29, 0.27], [0.88, 0.83, 0.72], [0.13, 0.17, 0.21]] (4-material limit noted where two-tone fabric lost). Window bowtie/triangulation in painter renders is a render_gltf_png depth-sort artifact, not scored as geometry; window count/placement/proportion scored. Detail pass: silhouette features (towers/spires/dormers/chimneys/porches) checked against nomination text/photos as noted above; no complexity-without-evidence regression beyond items in Largest discrepancy.
