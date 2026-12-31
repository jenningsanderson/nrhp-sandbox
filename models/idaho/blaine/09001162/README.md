---
nrhp_ref: 09001162
name: Rialto, Hotel, The
state: idaho
county: blaine
city: Hailey
address: 201 S. Main St.
gers_id: ce57677f-8cc6-4376-9d6f-d5bb5749875e
overture_version: 3
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -114.31530222857143
lat: 43.52020041428572
eave_height_m: 7.4
total_height_m: 8.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/09001162.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/09001162.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/09001162
sculpt: sculpt.py
anchor:
  lon: -114.31530222857143
  lat: 43.52020041428572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000004679e6e530945cc0d636c5e3a2c24540de3f715b36945cc07369577c9ec24540fa43334f2e945cc03de2468089c245408c5eb29627945cc06f6d97ec8ec245405029c0c128945cc08ca8e4f791c24540dd19b7e22c945cc0db519ca38ec24540e909f0822d945cc063015d4590c2454006932c712e945cc040a143858fc245405fc1ec542f945cc04ab956d691c2454031d692e92b945cc0d2d8a89894c24540fad005f52d945cc0bd6f7ced99c24540b3b112f32c945cc081c75cbe9ac24540a19c0d9e2e945cc002dc87179fc24540414c1d3f2f945cc0e4dc81959ec245404679e6e530945cc0d636c5e3a2c24540
  bbox:
  - -114.3158177
  - 43.5198212
  - -114.3149163
  - 43.520596
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 09001162 — Rialto, Hotel, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

1934 two-story brick-masonry hotel, two-part commercial block with modest Art Deco elements, approx 30ft wide x 85ft long, flat roof with parapets on three elevations, concrete/basalt foundation, full daylight basement, faces east onto Main St at SW corner of Main and Croy; one-car brick garage SW (contributing, demolished 2018). NPS Text/Photos PDFs not yet digitized (placeholder); description from Idaho SHPO nomination PDF via history.idaho.gov (search result) - flagged substitute source.

## Match decision

Point-in merged block footprint ce57677f score 90 area 2299m2 (whole Main St block, shared candidate with Watt Building). Historic hotel modelled as documented 9.1x25.9m scale inset along Main St frontage at NRHP point latitude, rest of block not modelled. Merged-footprint flag; duplicate-GERS grouping with 83000281 candidate list noted (Watt assigned its own small footprint).
Confidence: medium (merged inset, substitute text). Candidate score 90.0, dist 0.0m,
area 2298.8m2, Overture height 5.939096450805664.
Anchor = footprint ring vertex-mean (-114.31530222857143, 43.52020041428572), never the NRHP point
(-114.31556464899995, 43.520263148000026).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 119°,
   see sculpt.py), roof/tower massing per nomination; additions/merged mass
   demoted or inset at documented scale where noted.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos;
   unseen faces kept plain or minimally fenestrated, no invented grids.
3. Refinement: bands/cornices/parapets, chimneys, porch/balcony/steps,
   crosses/finials as documented; lettering not modelled.

Heights eave 7.4 m / total 8.1 m from nomination form,
documented dimensions and photo proportion (see sculpt.py SPEC note).
Wall [0.55, 0.28, 0.2, 1], roof [0.3, 0.26, 0.24, 1], accent [0.85, 0.8, 0.7, 1], texture brick.
Mapillary not used — NPS text/photos were sufficient except where a substitute
source is flagged above.

## Stage-5 fix (2026-12-30)

Two-part commercial/Art Deco east facade made legible: storefront base with daylight-basement windows, four upper sash bays between seated Deco fins, stepped parapet cap to documented total; regular six-bay side sash both floors (west side no longer inset/floating — openings offset from inset model centre, not merged-block centroid); plain dark sash, wall baseColorFactor. IDENTITY CAP UNCHANGED: NPS text/photos placeholder, footprint identity unverified, inset placement asserted — awaiting re-judge, no scores claimed.
`rounds/stage-5.gltf` = `candidate.gltf` (sculpt.py no-args). Awaiting independent re-judge; no new scores claimed, JUDGE.md unchanged.

## Judge reviews

# Independent judge — stage-3 — 09001162 Rialto, Hotel, The

Method: independent judge (not sculptor); rendered stage-3 in 4 rotations (azimuth 0/90/180/270) and compared with cache-tranche2-2 nomination text/photos sheets (Rialto: placeholder, see below). Wall colour judged from embedded texture average/palette, not the flat-shaded render tan. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped (see note).

## Scores
- massing/roof: 3.5
- openings/bays: 2.5
- features: 2.5
- materials/color: 4
- footprint fit: 2
- mean: 2.9

## Verdict
FAIL

## Largest discrepancy
Generic long brick block: two-part commercial/Art Deco east facade, daylight basement and parapet articulation do not read; side windows sparse and irregular.

## footprintProblem
true — IDENTITY NOT VERIFIED from cache: NPS Text/Photos are placeholders (Text.txt 76 bytes, not digitized); description rests on flagged Idaho SHPO substitute. Point lies in merged 2,299 m2 whole-block footprint shared with Watt candidate; 9.1x25.9 m inset placement along Main St is asserted, not evidenced. Footprint capped at 2.

## Final — independent re-judge stage-5 (2026-12-30)

Method: independent re-judge (not sculptor); rendered rounds/stage-5.gltf in 4 rotations (azimuth 0/90/180/270), regression-checked against stage-3 renders, compared with cache-tranche2-2 nomination text/photos. Pass bar: mean >= 3.5, no category < 3, footprint >= 3; merged/assumptive footprints capped, Miller/Rialto identity caps applied.

## Final scores
- massing/roof: 3.5
- openings/bays: 3.5
- features: 3.5
- materials/color: 4
- footprint fit: 2
- mean: 3.3

## Verdict
FAIL

## Largest discrepancy
Two-part Deco east facade, daylight-basement band and regular side sash now read vs stage-3 with no regression, but identity is unverified so the model cannot pass.

## footprintProblem
true — IDENTITY NOT VERIFIED: NPS Text/Photos placeholders, description rests on flagged Idaho SHPO substitute; point in merged 2,299 m2 whole-block footprint, inset placement asserted. Footprint capped at 2 (Rialto cap).
