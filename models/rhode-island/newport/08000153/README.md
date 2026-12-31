---
nrhp_ref: 08000153
name: St. Mary's Church Complex
state: rhode-island
county: Newport
city: Newport
address: 14 William St.
gers_id: 0ef016fd-9606-474b-a312-76d602f157bd
overture_version: 4
status: finished
publishable: true
held_reason: null
footprint_problem: one-of-several
lon: -71.312716
lat: 41.4840366
eave_height_m: 11.5
total_height_m: 31.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000153.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000153.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000153
sculpt: sculpt.py
anchor:
  lon: -71.312716
  lat: 41.4840366
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001f00000095f0845effd351c0cf3ea07df6bd44403c044477ffd351c04c5a4cc7f7bd444092c437b904d451c07cca7be6f6bd4440bc5aeecc04d451c04c885eebf7bd4440f2b5679604d451c02898d64bf8bd44409efc27c904d451c05778978bf8bd44404527f0f304d451c06f5e413ff8bd4440d99e0f8505d451c0286ac427f8bd4440443b5dcc05d451c0ab48e06af8bd4440a488b1f105d451c03474a213f8bd4440d3c732b305d451c0ec5113d8f7bd44405c21078005d451c02fa93528f5bd4440b68075c105d451c0a0ee4d1df5bd44401ba5a6b805d451c03b29dda7f4bd44400fe0e30206d451c083ef479bf4bd44409e6cb9e905d451c07819b446f3bd4440aa317c9f05d451c030534953f3bd4440ebdbee8a05d451c03d1ba842f2bd44405ddceb4905d451c0cbd58f4df2bd444027254e3805d451c06d8bd761f1bd4440dae6c6f404d451c09005966df1bd44404b2cdfe904d451c0a88f1bd9f0bd4440f847293204d451c097804ef7f0bd444051627c3d04d451c07ef6c88bf1bd4440cb90195effd351c0ae8ed25bf2bd444089737918ffd351c0d1089167f2bd444030873831ffd351c030dd7fbff3bd4440d1c952ebfdd351c0d10259f4f3bd4440f54311f7fdd351c09b311697f4bd4440dd2f551ffed351c0706479b2f6bd444095f0845effd351c0cf3ea07df6bd4440
  bbox:
  - -71.3128669
  - 41.4839126
  - -71.312373
  - 41.4841475
quality:
  verdict: PASS
  score: 4.2
  scores_massing_openings_features_materials_footprint:
  - 4.5
  - 4.5
  - 4.5
  - 4.0
  - 3.5
  footprint_fit: 3.5
  held_reason: null
  sculptor_agent: b04b3bdb-e7d9-4237-a66d-e180ca5172ad
  judge_agent: e77d93d8-257a-44bc-a41c-351054b54efb
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 08000153 — St. Mary's Church Complex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate). Stage-3 = candidate
(sha256 `8b3b4d126b5bd5b0efec9f47d05a551c761fe22c4f05f577eec06d83aa5e347c`), verified standalone from this folder
(`rm candidate.gltf && python3 sculpt.py`, exit 0, 2026-12-31) and by hash
equality with `rounds/stage-3.gltf`. Facade-facing renders checked against
nomination text/photos; blank walls and glazing fixed before finishing.
**Sculptor only — held, publishable false, awaiting independent judge; no
score or verdict claimed. No JUDGE.md (separate judge follows).**

## Evidence (nomination Section 7 read; photos viewed where digitized)

Church 1848–52, Gothic Revival, rectangular "129 ft long × 72 ft wide", heavily buttressed coursed reddish-brown brownstone, faces west onto Spring Street, tall one-storey nave with clerestory, steeply pitched slate gable roof, one-storey shed-roof side aisles, west facade triple-lancet window with quatrefoil in gable, projecting front-gabled west porch, east apse with five-lancet window, NW corner-buttressed bell tower with three stages, crenellated top and tall slender octagonal spire with cross finial. North/south: seven double-lancet clerestory and six double-lancet aisle windows per side, stepped buttresses. School east and rectory south not modelled. Nomination photos viewed.

## Match decision

REJECTED top candidate 1d974ce8-eb01-400d-ad27-0cfba6b71886 (score 33.3, dist 6.7 m, area 461.0 m²) as the former school/parish centre east of the church, not the church. REASSIGNED to 0ef016fd-9606-474b-a312-76d602f157bd, Overture v4, score 19.8, dist 35.2 m, area 675.6 m², name-exact "Saint Mary Catholic Church" (name-sim 0.60), bbox 41.2 × 26.0 m matching documented 129 × 72 ft church west of the school. Provisional reassignment by name/plan, flagged; complex one-of-several.
Anchor = footprint ring vertex-mean (-71.3127160, 41.4840366), never the NRHP point.

## Sculpt notes

East-west nave with clerestory and shed side aisles, steep slate gable roof, west porch and triple-lancet/quatrefoil facade, NW square tower (stages, louvered arches, crenellation, octagonal spire, cross), east apse with five-lancet window, buttresses, seven clerestory + six aisle Gothic windows per side, brownstone walls, dark stained glass. Heights: aisle eave 6.5 m, nave eave 11.5 m/ridge 17.5 m, tower 21 m, spire top 31 m (Overture h9.39 rejected as total).
Explicit documented `baseColorFactor` on every material (wall/roof/accent/
trim) verified in the glTF; long walls/roofs/gables panelized (~0.6–1.8 m);
opening planes proud of walls; subdivided glazing as coherent dark grids;
signature features at documented scale. Unseen elevations follow the
documented rhythm; fine ornament is bands/blocks. Held, publishable false.

## Judge reviews

# Judge review — 08000153 St. Mary's Church Complex (Newport tranche N1, independent judge, stage-3)

Independent depth-2 judge; did not sculpt this model. Candidate hash verified
equal to rounds/stage-3.gltf (md5 match) before judging. Own facade-facing
z-buffer renders at az 0/90/180/270 in cache-newport-1/judge-renders/judge-08000153.png,
checked against README, nomination Section 7 text and digitized photos where present.

## Final scores
- massing: 4.5
- openings: 4.5
- features: 4.5
- materials: 4.0
- footprint: 3.5
- mean: 4.20

## Verdict
pass

## Largest discrepancy
White triangular shard at apse roof (az90); tower largely blank on az0 face; brownstone overly dark/red.

## footprintProblem
one-of-several

## Identity
Provisional reassignment accepted: former-school top candidate rightly rejected; name-exact Saint Mary Catholic Church footprint, bbox 41.2x26.0 m vs documented 129x72 ft, west of school. Complex one-of-several; school/rectory unmodelled.

## Justification
Nave+clerestory+shed aisles, steep slate gable, west triple-lancet/quatrefoil/porch, NW buttressed tower with crenellation, octagonal spire and cross, east apse five-lancet, 7 clerestory + 6 aisle double-lancets/side all match text/photos. Buttresses subtle, spire dormers tiny.

## Fix list
- Remove apse white shard
- Louvered tower arches on all faces; strengthen buttresses/crenellation
- Lighten brownstone toward coursed reddish-brown
