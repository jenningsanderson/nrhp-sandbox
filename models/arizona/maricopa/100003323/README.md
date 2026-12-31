---
nrhp_ref: '100003323'
name: Celebrity Theatre
state: arizona
county: maricopa
city: Phoenix
address: 440 N 32nd St.
gers_id: 0049132e-f67f-48a6-8384-f0365e866f11
overture_version: 1
status: finished
held_reason: null
lon: -112.01473193
lat: 33.45442205
eave_height_m: 10.5
total_height_m: 12.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003323.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003323.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003323
sculpt: sculpt.py
anchor:
  lon: -112.01473193
  lat: 33.45442205
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000015000000bd23be6eec005cc03f90bc7328ba4040b7d9b342ec005cc06174d42c2bba4040e0cb8e9eec005cc0774e0efa2dba4040f21cdb7ced005cc06a52657330ba404098b734c8ee005cc0b7a1bd5532ba4040328dcb5df0005cc03994467133ba404078921914f2005cc098f8a3a833ba40409b1da9bef3005cc0c291f6f532ba404094e46f31f5005cc082d6b26b31ba40403b3aae46f6005cc0beb21c322fba4040c9acdee1f6005cc02b89ec832cba40406aa4a5f2f6005cc00877c2a629ba404058dd8f80f6005cc099c7500427ba40407610e099f5005cc0c96bcaba24ba40401853fa53f4005cc06508b60023ba40402a9611cdf2005cc07d08050022ba404043c70e2af1005cc05a6034d021ba4040ebb2f391ef005cc0778d4c7622ba40401566eb2aee005cc0359886e123ba404004d08316ed005cc0e7502bf125ba4040bd23be6eec005cc03f90bc7328ba4040
  bbox:
  - -112.0150725
  - 33.4541569
  - -112.0144202
  - 33.4547015
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.8
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.0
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

# 100003323 — Celebrity Theatre

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence

Celebrity Theatre icosagonal (20-sided) concrete building, inverted-cone roof of wedge double-tees on T columns, projecting pods between columns except four entrances, three levels. NPS Text fetched cache-first (Photos PDF is a not-digitized stub for
recent listings; photos are embedded in the Text PDF where digitized). Section 7 read.
Mapillary not used.

## Match decision

Chosen GERS `0049132e-f67f-48a6-8384-f0365e866f11` v1, score 115.0, dist 0.0 m,
area 2840 m², Overture height 12.3, name Celebrity Theatre.
Point-in-footprint / score>=34 with margin over next candidate.
Anchor = footprint ring vertex-mean (-112.01473193, 33.45442205), never the NRHP point [-112.01474999999999, 33.454439000000036].

## Model / stages / palette / heights

1. Massing: footprint-rooted 60.3×59.7 m frame at 13.7°, ranges/roof per evidence.
2. Openings/features: regular bay rhythm on each range wall plane, door clear of window bays.
3. Refinement: porch/tower/chimney/parapet/bands as documented in sculpt.py; accent near-black is dark glass only.

Wall [0.78, 0.74, 0.68, 1] texture ashlar; roof [0.66, 0.62, 0.56, 1]. Eave 10.5 m / total 12.3 m.
Gaps/inference flagged in held_reason and evidence; unseen elevations follow documented rhythm.

## Stage 5 (judge fix)

Panelized planes (~1.6 m); openings are flat dark strip panels (sub-panelled, trim backing) on modelled wall planes only — no bbox-wall rows, no bowtie/fan accent windows. Roofs are true intersecting ranges with valley planes (no crossing shards); porches/balconies/dormers attached to/seated on the modelled block; flat roofs inset behind parapets where applicable. Defining fix: 20-sided drum from footprint polygon, inverted-cone wedges seated on rim/tension ring at wall top (no gap ring/disc), T columns, pods aligned to facets with large strip windows, four entrance facets with canopies. Regression vs stage-3: no evidenced feature deleted (unevidenced items named above removed only); GERS/footprint/anchor unchanged. Identity/evidence caps from JUDGE.md unchanged where noted.

## Judge reviews

# Judge — 100003323 Celebrity Theatre

Scores: 3/2/2/3/4 = 2.80
Verdict: HELD
Largest discrepancy: inverted-cone roof reads as a flat disc floating above the drum with a white gap ring; pods are axis-aligned shard boxes
footprintProblem: none

Evidence: icosagonal (20-sided) concrete building, inverted-cone roof of wedge double-tees on T columns with tension/compression rings, projecting pods between columns except four entrances, three levels. Renders front/opposite near-identical: circular drum (20 sides barely read), grey disc roof with rim at 12.3m above 10.5m wall leaving a pale gap, centre dip to 10.8m invisible, pod boxes protrude as irregular shards, huge dark pod windows in code render as tiny specks, entrances indistinguishable. Concrete palette plausible; ashlar TEXTURE ignored.

Regression/detail: candidate == stage-3. Confident point-in/name footprint. Inverted cone not readable, roofless-looking gap ring, pod/column/entrance rhythm absent, openings unevidenced on pods.
Pass bar mean>=3.5, none<3, footprint>=3 not met.

## Re-judge (stage-5, separate agent)

Final scores: 4/4/4/3/4 = 3.80
Verdict: PASS
Largest discrepancy: inverted cone still reads near-flat from above; centre dip is shallow in render
footprintProblem: none

20-sided drum from footprint polygon, inverted-cone wedges seated on the rim/tension ring at wall top with no gap ring or floating disc, T columns at facet vertices, pods aligned to facets with large strip windows, four entrance facets with canopies. Concrete palette plausible, ashlar texture ignored. Regression vs stage-3: floating disc/gap, shard pods and speck windows fixed, no evidenced feature deleted; cone dip verified in sculpt.py (12.05 m rim to centre dip), painter raggedness aside. Candidate == stage-5.

Pass bar mean>=3.5, none<3, footprint>=3 met.
