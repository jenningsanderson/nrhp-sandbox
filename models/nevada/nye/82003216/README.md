---
nrhp_ref: 82003216
name: Bass Building
state: nevada
county: nye
city: Tonopah
address: 119 St. Patrick
gers_id: c920be91-2df5-4f30-aade-c06d795f6226
overture_version: 1
status: finished
held_reason: null
lon: -117.231629
lat: 38.06754085
eave_height_m: 7.3
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003216.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003216.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003216
anchor:
  lon: -117.231629
  lat: 38.06754085
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000030b4df7fd04e5dc04b276d05a8084340fe481119d64e5dc035f10ef0a4084340e0320285d54e5dc095bd0056a2084340139ed0ebcf4e5dc0abf35e6ba508434030b4df7fd04e5dc04b276d05a8084340
  bbox:
  - -117.2318175
  - 38.0674541
  - -117.2314405
  - 38.0676276
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 3.0
  - 4.0
  - 5.0
  footprint_fit: 5.0
  held_reason: null
  sculptor_agent: 8754762b-96cc-4d57-ab88-595eb260a047
  judge_agent: 0036c14d-0122-48da-8d2f-4c7049ec742b
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003216 — Bass Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Two-story, 30 ft wide x 100 ft long, low hipped corrugated-steel roof; front 60 ft (1904) stone, coursed dressed front facade 24 ft high, pair of windows separated by doorway at both levels (upper door filled ca.1917), random stone sides with four evenly placed segmental-arch windows per level, 1913 rear extension wood frame clad in pressed-ashlar steel siding matching massing (rear photo 1980 viewed).

## Match decision

REASSIGNED by name+exact size: chosen named Bass Building c920be91 sides 31.7x9.3 m vs documented 30.5x9.1 m, 67.0 m from point; top 2c1f86d7 assigned to Brokers Exchange instead (duplicate-GERS avoided).
Anchor = footprint ring vertex-mean (-117.231629, 38.06754085),
never the NRHP point [-117.23172614799995, 38.06819804300005]. Footprint 296.4 m2,
dist 67.0 m, score 25.0, sources ['OpenStreetMap'],
name Bass Building. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure/site candidates not sculpted;
Frame Cottage/Gregovich held no-model, see tranche report).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per nomination description and photos.
3. Materials/refinement: palette/texture (stone), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 7.3 m, total 8.8 m. Front facade documented 24 ft = 7.3 m eave; low hip ridge inferred.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Judge reviews

# Judge review — 82003216 Bass Building

Independent judge (did not sculpt this model), Nevada Nye tranche2-4a/4b,
stage-3 candidate. Evidence: README evidence/match record, nomination
Section 7/survey text and photos in cache-tranche2-4a, depth-buffer renders of
candidate.gltf from two azimuths (pipeline painter-sort occlusion not
scored), and sculpt.py WALL/ROOF/TEXTURE palette (renderer ignores wall
texture colour, so materials scored from palette/texture, not tan render).
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 4/4/3/4/5 = 4.00
Verdict: PASS
Largest discrepancy: Front pair-of-windows-plus-doorway at both levels and segmental-arch/keystone detailing are faint; stone-to-pressed-ashlar rear extension change is not distinguished.
footprintProblem: none

## Assessment
Named exact-size footprint (31.7x9.3 vs 30.5x9.1 m), low hip and four side windows per level correct.

## Regression / detail checks
First judged round (stage 3, no prior judged version): window/opening
regularity checked — regular rectangular sash/bays, no irregular
overlapping openings introduced. Silhouette details (dormers, chimneys,
porch/turret/dome/signage as applicable) checked against nomination
text/photos; discrepancies are in Largest discrepancy / fix instructions,
not renderer occlusion.

## Fix instructions
Contrast front openings, add segmental arches/keystones, differentiate rear extension siding from stone front/sides.
