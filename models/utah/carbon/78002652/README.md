---
nrhp_ref: 78002652
name: Price Municipal Building
state: utah
county: carbon
city: Price
address: 200 East and Main St.
gers_id: f50ae014-ef5e-4fe4-a955-b4f7cb74265b
overture_version: 4
status: held
lon: -110.80805445555556
lat: 39.60013068888889
eave_height_m: 8.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002652.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002652.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002652
anchor:
  lon: -110.80805445555556
  lat: 39.60013068888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000005bfff85cb7b35bc081728005d5cc43408c0bac88bfb35bc0a5ec3e11d5cc4340df09078cbfb35bc02b3f5f69cfcc4340e92c0ec2b7b35bc09c84775ecfcc43407eece4c2b7b35bc0e47e2ce9cdcc4340fc276ecbb6b35bc05bf745f8cdcc4340b954a52daeb35bc0ea831bdfcdcc43402495ce2caeb35bc08eb0a888d3cc4340f0becf5db7b35bc0dba91496d3cc43405bfff85cb7b35bc081728005d5cc4340
  bbox:
  - -110.8085661
  - 39.6000327
  - -110.8075058
  - 39.6002523
publishable: false
footprint_problem: unsure-match
quality:
  verdict: HELD
  score: 2.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.0
  - 2.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: fca3ac15-1ff7-44e0-88b8-c46c362bf218
  judge_agent: 76f4fcbe-7330-4864-9ee0-f15587e7d839
  fix_agent: e7b85ba2-1860-4232-bce1-9a4b04f71983
  rejudge_agent: 74525774-292a-41c0-a271-06d9d51853a7
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.4, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
---

# 78002652 — Price Municipal Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

Two-story flat-roofed irregular roughly-rectangular WPA municipal building, concrete + light brick, city offices, auditorium/gymnasium (now museum), fire-station garage NE corner, entrances north (Main) and west (200 East foyer). Photos pp.1-4 viewed: flat parapet, regular punched windows, projecting entrance bay, flagpole.

## Match decision

Top candidate point-in score 90, named 'Prehistoric Museum' (gym/museum wing), 1741 m2; adjacent c5f7d4ad 'Price City Hall' (1200 m2, score 53) tiles with it as one complex. Modelled footprint is the matched GERS only; identity held as complex-part.
Anchor = footprint ring vertex-mean (-110.80805445555556, 39.60013068888889), never the NRHP
point [-110.80783772999996, 39.60004434500007]. Footprint 1741.4 m2, dist 0.0 m,
score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name Prehistoric Museum.
Duplicate-GERS check within tranche UT-5: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: brick wall texture, trim bands, brackets/columns/
   chimneys/signage panels as documented; lettering not modelled.

Heights: eave 8.2 m, total 8.6 m. Parapet 8.2/total 8.6 m, two tall stories from photos; Overture height 5.44 m rejected as ML underestimate.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 (fix round)

Largest discrepancy first: rebuilt walls to the full matched L footprint at two-story height with flat roof cap inside a parapet — the cantilevered slab over a partial low volume is gone. Projecting Main (north) and 200 East (west) entrance bays, regular punched windows both floors on all elevations, fire-station garage doors at east end, light-brick tone, dark glass. Complex-part footprint identity remains held. `rounds/stage-5.gltf` = candidate; rendered and viewed.

## Judge reviews

# Independent judge — 78002652 (carbon)

Judge did not sculpt this model. Candidate rendered with pipeline/render_gltf_png.py (plus opposite-azimuth render of same candidate.gltf) and compared with nomination photos/Section 7 evidence in cache-ut5 and building README.

Scores (each /5):
- Massing/roof: 1/5
- Openings/bays: 2/5
- Features: 1/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 1/2/1/2/2 = 1.60
Verdict: HELD
Largest discrepancy: A huge thin roof slab cantilevers far beyond a partial low wall volume; the two-story municipal/gym block and entrance bay do not exist as massing.
footprintProblem: unsure-match

Fix instructions: Rebuild walls to full matched footprint at two-story height with flat parapet (no cantilever slab), projecting Main/200E entrances, regular punched windows, fire-station garage; resolve complex-part footprint.

## Re-judge (independent, stage-5 candidate)

Re-judge did not sculpt, fix, or previously judge this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut5 nomination photos/Section 7 evidence, README, prior JUDGE.md, and stage-3 render for regression. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Re-judge scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: Cantilever slab is gone and L walls are full-height, but roof still reads as sloped planes not flat parapet, windows are tiny, and Main/200E entrance bays and fire-station garage do not read; complex-part footprint unresolved.
footprintProblem: unsure-match
Regression check: Major improvement vs stage-3 massing; no opening regression (regular punched rhythm), complexity is evidence-based.
