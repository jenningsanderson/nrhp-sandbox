---
nrhp_ref: '100002209'
name: Borah House
state: arizona
county: maricopa
city: Phoenix
address: 72 East Country Club Dr.
gers_id: c73b7797-b52a-4c8a-b2cc-ad3fe89a16de
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.06042173
lat: 33.4814282
eave_height_m: 6.0
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100002209.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100002209.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100002209
sculpt: sculpt.py
anchor:
  lon: -112.06042173
  lat: 33.4814282
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000006c938ac6da035cc055dae21a9fbd404084d558c2da035cc08f705af0a2bd4040838769dfdc035cc05fecbdf8a2bd4040838769dfdc035cc0b4aed172a0bd4040473b6ef8dd035cc0842a357ba0bd40402ff99ffcdd035cc0446ff1f09ebd404076711b0de0035cc014eb54f99ebd40408db3e908e0035cc04eb51666a1bd40405167ee21e1035cc01f317a6ea1bd404039252026e1035cc044a33b889dbd40405281936de0035cc044a33b889dbd40403a3fc571e0035cc0f27c06d49bbd404072361d01dc035cc051853fc39bbd40408978ebfcdb035cc0265646239fbd40406c938ac6da035cc055dae21a9fbd4040
  bbox:
  - -112.060617
  - 33.481316
  - -112.060227
  - 33.481536
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100002209 — Borah House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence

1935 Mediterranean Revival Borah House, two-story 6,546 sq ft, brick with stucco finish, tile roof overhanging eaves, multi-light casements, four concrete screens on front windows. NPS Text fetched cache-first (Photos PDF is a not-digitized stub for
recent listings; photos are embedded in the Text PDF where digitized). Section 7 read.
Mapillary not used.

## Match decision

Chosen GERS `c73b7797-b52a-4c8a-b2cc-ad3fe89a16de` v2, score 90.0, dist 0.0 m,
area 528 m², Overture height 4.196002006530762, name None.
Point-in-footprint / score>=34 with margin over next candidate.
Anchor = footprint ring vertex-mean (-112.06042173, 33.48142820), never the NRHP point [-112.06039899999996, 33.48136400000004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 24.3×36.1 m frame at 89.5°, ranges/roof per evidence.
2. Openings/features: regular bay rhythm on each range wall plane, door clear of window bays.
3. Refinement: porch/tower/chimney/parapet/bands as documented in sculpt.py; accent near-black is dark glass only.

Wall [0.88, 0.8, 0.66, 1] texture stucco; roof [0.62, 0.3, 0.2, 1]. Eave 6.0 m / total 7.8 m.
Gaps/inference flagged in held_reason and evidence; unseen elevations follow documented rhythm.

## Stage 5 (judge fix)

Panelized planes (~1.6 m); openings are flat dark strip panels (sub-panelled, trim backing) on modelled wall planes only — no bbox-wall rows, no bowtie/fan accent windows. Roofs are true intersecting ranges with valley planes (no crossing shards); porches/balconies/dormers attached to/seated on the modelled block; flat roofs inset behind parapets where applicable. Defining fix: tile hip ranges abutting with valleys, multi-light casements, four front concrete screen grids proud of upper casements, arched entry (unevidenced porch slab removed). Regression vs stage-3: no evidenced feature deleted (unevidenced items named above removed only); GERS/footprint/anchor unchanged. Identity/evidence caps from JUDGE.md unchanged where noted.

## Judge reviews

# Judge — 100002209 Borah House

Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: tile hip masses cross as shards; multi-light casements and four front concrete screens are absent, replaced by tiny bowties
footprintProblem: too-big

Evidence: 1935 Mediterranean Revival two-storey 6,546sqft, brick stucco finish, tile roof overhanging eaves, multi-light casements, four concrete screens on front windows. Renders: main+secondary red hip roofs intersect with pale shards and excessive roof dominance, regular tiny bowtie windows both floors all bbox sides, small unevidenced porch slab on two columns. No screens, no casement rhythm, no entry hierarchy. Stucco/tile palette right; renderer ignores stucco TEXTURE, accent dark glass.

Regression/detail: candidate == stage-3. Bbox ranges exceed 528m2 footprint. Roof shards, bbox/bowtie openings, porch unevidenced, defining concrete screens missing.
Pass bar mean>=3.5, none<3, footprint>=3 not met.

## Re-judge (stage-5, separate agent)

Final scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: long side elevations are largely blank; the four screened front casements carry the identity on one projection only
footprintProblem: none

Tile hip ranges abut with valleys, no shards; four front concrete screen grids sit proud of upper multi-light casements, arched entry present, unevidenced porch slab removed. Sculpt.py openings are regular strip casements, but side/rear faces are sparse in both renders. Stucco/tile palette right, texture ignored. Regression vs stage-3: crossing hips, bowties and unevidenced porch fixed; blank-elevation simplification remains. Candidate == stage-5.

Pass bar mean>=3.5, none<3, footprint>=3 not met.
