---
nrhp_ref: '100003064'
name: Phoenix Motor Company
state: arizona
county: maricopa
city: Phoenix
address: 401 W Van Buren St.
gers_id: 021f7bc3-2b6c-41ca-b002-988ed36a7c10
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07953704
lat: 33.45113894
eave_height_m: 7.5
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003064.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003064.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003064
sculpt: sculpt.py
anchor:
  lon: -112.07953704
  lat: 33.45113894
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000008d1656e01a055cc096bb8564b7b9404057b2632310055cc084acb882b7b94040bced9d2c10055cc03c17a133c4b940408a26ab7d15055cc066964e35c4b94040f566d47c15055cc0730289dcc2b940407e78f1d915055cc0de42b2dbc2b94040b31886d915055cc025adf886c2b9404042469b3e16055cc091ed2186c2b9404078e62f3e16055cc04f464bd4c1b94040c40a123617055cc0c7968a32c0b940406a7121ea19055cc04a19822dc0b940409f5335e61a055cc0219ad42bc0b94040b79503e21a055cc0e8514c39bab94040b79503e21a055cc048d04ebcb9b940408d1656e01a055cc096bb8564b7b94040
  bbox:
  - -112.0797668
  - 33.4509092
  - -112.07911
  - 33.4513003
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 4.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100003064 — Phoenix Motor Company

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence

Phoenix Motor Company 1930 Spanish Colonial Revival 100x142ft + 1939 addition 100x100ft, stucco-clad brick, wooden bowstring trusses, corniced storefront parapet partially clay tile, arched double glass doorway, relieving arched windows, large storefront glass. NPS Text fetched cache-first (Photos PDF is a not-digitized stub for
recent listings; photos are embedded in the Text PDF where digitized). Section 7 read.
Mapillary not used.

## Match decision

Chosen GERS `021f7bc3-2b6c-41ca-b002-988ed36a7c10` v1, score 90.0, dist 0.0 m,
area 2254 m², Overture height 9.1, name The Van Buren.
complex: 1930 building + 1939 addition both in footprint, modelled as two ranges
Anchor = footprint ring vertex-mean (-112.07953704, 33.45113894), never the NRHP point [-112.07944499999996, 33.45111000000003].

## Model / stages / palette / heights

1. Massing: footprint-rooted 60.9×43.1 m frame at 0.3°, ranges/roof per evidence.
2. Openings/features: regular bay rhythm on each range wall plane, door clear of window bays.
3. Refinement: porch/tower/chimney/parapet/bands as documented in sculpt.py; accent near-black is dark glass only.

Wall [0.88, 0.79, 0.63, 1] texture stucco; roof [0.5, 0.44, 0.38, 1]. Eave 7.5 m / total 9.6 m.
Gaps/inference flagged in held_reason and evidence; unseen elevations follow documented rhythm.

## Stage 5 (judge fix)

Panelized planes (~1.6 m); openings are flat dark strip panels (sub-panelled, trim backing) on modelled wall planes only — no bbox-wall rows, no bowtie/fan accent windows. Roofs are true intersecting ranges with valley planes (no crossing shards); porches/balconies/dormers attached to/seated on the modelled block; flat roofs inset behind parapets where applicable. Defining fix: bowstring vault strips panelized, corniced/tile parapets, full-size storefront glass + arched double doorway + relieving arch windows on front/corner faces, sparse rear openings. Regression vs stage-3: no evidenced feature deleted (unevidenced items named above removed only); GERS/footprint/anchor unchanged. Identity/evidence caps from JUDGE.md unchanged where noted.

## Judge reviews

# Judge — 100003064 Phoenix Motor Company

Scores: 3/2/3/3/3 = 2.80
Verdict: HELD
Largest discrepancy: large storefront glass and arched double doorway are absent; openings are tiny arch slits on every bbox wall
footprintProblem: complex

Evidence: 1930 Spanish Colonial Revival 100x142ft + 1939 addition 100x100ft, stucco brick, wooden bowstring trusses, corniced storefront parapet partially clay tile, arched double glass doorway, relieving arched windows, large Van Buren/corner storefront glass. Renders: two ranges with segmented bowstring-curved roofs read as a shallow vault (credit), parapet/tile bands present, but walls are plain pale bbox rectangles, windows tiny dark arch shards in regular rows on all sides, no storefront glazing, no entry arch hierarchy, roof strips show shard seams. Stucco palette plausible; renderer ignores TEXTURE, accent dark glass only in slits.

Regression/detail: candidate == stage-3 byte-identical; script matches on inspection. Complex two-building footprint modelled as two ranges, footprintProblem complex. Bbox openings, bowtie/arch shards, bowstring present but storefront/parapet detail defining the type absent.
Pass bar mean>=3.5, none<3, footprint>=3 not met.

## Re-judge (stage-5, separate agent)

Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: bowstring vault strips stop short of the 1939 addition front, leaving a roofless/open strip over the storefront range
footprintProblem: complex

Two ranges with panelized bowstring vaults, corniced/tile parapets, full-size storefront glass, arched double doorway and relieving arch windows on front/corner faces, sparse rear openings — defining storefront now present and regular in sculpt.py. But vault strips span only to the 1930 front line, so the addition front strip reads open/roofless in the front render. Stucco palette plausible, texture ignored. Regression vs stage-3: tiny arch slits/bowties fixed; roofless strip is a new stage-5 defect. Candidate == stage-5.

Pass bar mean>=3.5, none<3, footprint>=3 not met.
