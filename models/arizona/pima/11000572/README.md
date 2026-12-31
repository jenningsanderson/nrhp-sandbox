---
nrhp_ref: '11000572'
name: Hall, Lewis D.W., House
state: arizona
county: pima
city: Tucson
address: 3160 E. Via Celeste
gers_id: 0e052d83-ddde-436e-97ec-50787e0784d5
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; identity_held assumptive nearest, footprint incl carport/office
  links
lon: -110.9255366
lat: 32.30419762
eave_height_m: 3.5
total_height_m: 5.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000572.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000572.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000572
sculpt: sculpt.py
anchor:
  lon: -110.9255366
  lat: 32.30419762
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001100000029102cfd3abb5bc0a6608db3e9264040a65f22de3abb5bc04d5d43bae92640406600039c39bb5bc00b5751cdf6264040d03d90613abb5bc0403c0103f7264040dc8c89833abb5bc0beed539ff5264040c48c3a843bbb5bc077cbc463f526404017748c753bbb5bc08f2738abf42640406aa0f99c3bbb5bc042340411f326404040f09d3d3cbb5bc0198744ebf22640408ebbf7263cbb5bc0a8d19ad5f12640404c3f975f3cbb5bc0d975148cef2640400aa359d93ebb5bc0af3e1efaee2640402dc1f39c3ebb5bc069b23511ec26404081abe1c73dbb5bc0b74f7dd6eb264040c98bf1063dbb5bc087f9f202ec264040349e08e23cbb5bc0175eee38ea26404029102cfd3abb5bc0a6608db3e9264040
  bbox:
  - -110.925711
  - 32.304007
  - -110.9253912
  - 32.3044132
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
  - 4.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; identity_held assumptive nearest, footprint incl carport/office
    links
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 11000572 — Hall, Lewis D.W., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate).
Status held: stage-5 fix awaiting independent re-judge (judge scores in JUDGE.md).

## Evidence

1953 Joesler Ranch, 2550 sq ft elongated white burnt-adobe box, large tall steel casements dark brown, overhanging hipped red Mission tile roof open soffits, large imposing front chimney. Section 7 read.

## Match decision

Chosen GERS `0e052d83-ddde-436e-97ec-50787e0784d5` v4, score 30.8, dist 9.2 m,
area 611.9 m², sources Microsoft ML Buildings, evidence ['dist 9.2m'].
identity_held: nearest 9.2m score30.8 area612m2 incl carport/office links; shrunk to documented house.
Anchor = footprint ring vertex-mean (-110.92553660, 32.30419762), never the NRHP point
(-110.92560412099999, 32.30437847700006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 26×10 m modelled mass on footprint axes
   (u at 74.9°), roof/massing per evidence above; merged/terrace footprints shrunk
   to documented building dimensions where stated in match decision.
2. Openings/features: bay rhythm, doors and windows per Section 7/substitute evidence,
   on modelled walls only.
3. Refinement: parapet/cornice bands, vigas/porch columns, chimneys, towers,
   steps and defining features as documented; no unevidenced dormers/signage;
   flat roofs pale behind parapets, dark glass accent.

Heights eave 3.5 m / total 5.2 m from nomination form and photo proportion.
Gaps/inference flagged in held_reason and match decision; unseen elevations follow
documented rhythm. Mapillary not used.

## Stage 5 fix round (az7-2)

5. Stage 5 fix: 26x10+solid carport shrunk to documented 2550sqft (20x9 main+office link); carport rebuilt open posts+tile slab with storage box; rafter tails both eaves, imposing front chimney enlarged, texture stucco. Regression vs stage 3: documented identity features and regular opening rhythm kept, no unevidenced dormers/signage added; complexity only where judge cited missing documented form. Palette wall [0.93, 0.91, 0.86, 1] roof [0.64, 0.32, 0.22, 1] accent(dark glass) [0.12, 0.14, 0.16, 1], texture stucco; flat roofs pale trim where applicable. Awaiting independent re-judge; held caveats above unchanged.

## Judge reviews

# Judge review — 11000572 Hall, Lewis D.W., House

Separate critical judge (never sculptor), tranche az7-2. Evidence: Section 7 / substitute evidence in cache-az7-2 (text-led; NPS Photos PDFs in cache are placeholder/not-digitized for most refs), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py. Materials judged from sculpt.py WALL/ROOF/ACCENT/TEXTURE palette and README, not render wash alone. Do not edit sculpt.py per judge brief.

Scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: identity_held assumptive nearest footprint (612 m2 incl. carport/office links); solid carport wing and overscale vs 2,550 sq ft house
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3.

## Critique
Elongated white box, overhanging hipped red Mission-tile roof, large tall casements and imposing front chimney match Section 7 well. Open soffits only hinted by trim sticks; carport is solid mass with door slab. Identity cap: footprint 2.

## Regression / detail check
Window/opening regularity checked in render and sculpt.py bay lists: openings are regular/repeated, no irregular overlapping window regression; bowtie artifacts are renderer triangulation, not geometry. Silhouette details checked against evidence (chimneys, towers/crosses/weathervanes, dormers, porches/arcades, domes, signage): no unevidenced dormers/signage/statues added; documented silhouette items are noted above where present, simplified, or missing. Complexity without evidence is limited to generic bay rhythm on unseen elevations, flagged in critique.

## Re-judge after stage-5 fix (separate critical judge, never sculptor/fixer)

Evidence: Section 7 / substitute evidence in cache-az7-2 (NPS Photos PDFs placeholder/not-digitized for most refs; labelled honestly), README palette/match, candidate.gltf render via pipeline/render_gltf_png.py compared with rounds/stage-3.gltf (candidate verified identical to rounds/stage-5.gltf). Materials judged from sculpt.py palette/README, not render wash alone. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar mean>=3.5, none<3, footprint>=3. Identity caps applied honestly.

Final scores: 4/3/4/4/2 = 3.4
Verdict: HELD
Largest discrepancy: identity_held assumptive nearest footprint (612 m2 incl. carport/office links, score 30.8, 9.2 m); front chimney still not imposing in render
footprintProblem: too-big

### Critique
Elongated white burnt-adobe box shrunk to documented 2,550 sq ft (20x9 m main + office link), overhanging hipped red Mission tile roof with rafter tails both eaves, large tall casements, and carport rebuilt open (posts + tile slab + storage box) per Section 7. White/tile palette [0.93,0.91,0.86]/[0.64,0.32,0.22] correct. Identity cap honest: assumptive match and oversize linked footprint, footprint 2.

### Regression / detail check
Vs stage-3: solid carport opened and overscale corrected - improvement. Openings regular tall rhythm, no overlap regression. Chimney/rafter-tail/carport silhouette present (chimney underscaled); no unevidenced dormers/signage.
