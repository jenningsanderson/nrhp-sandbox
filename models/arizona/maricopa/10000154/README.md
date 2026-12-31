---
nrhp_ref: '10000154'
name: Asbury, Cline R. / Riney B. Salmon House
state: arizona
county: maricopa
city: Phoenix
address: 7801 N. Central Ave.
gers_id: 0711a002-ca30-44df-8834-c46ea23a13d9
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.07348224
lat: 33.55143399
eave_height_m: 6.0
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000154.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000154.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000154
sculpt: sculpt.py
anchor:
  lon: -112.07348224
  lat: 33.55143399
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001b0000005d0e057db3045cc046afab6e9ac6404050b637aeb5045cc02235ed629ac64040325871aab5045cc047fd9a5198c64040d3f6afacb4045cc0c47aa35698c640405679a7a7b4045cc0a7f79edb95c6404020634914b5045cc0e9b81ad995c6404003058310b5045cc073ea14f593c64040d39453f1b5045cc0f66c0cf093c640407f96f8edb5045cc0e535655d92c64040382f4e7cb5045cc0a374e95f92c64040d90f0c7bb5045cc0bbfe6ecb91c64040a4891cc7b4045cc0a4bca0cf91c64040508bc1c3b4045cc08d800a4790c64040217dee5fb4045cc0b6ffb74890c640408cbd175fb4045cc0daef3fe88fc6404021246651b3045cc0ec2c1fee8fc64040e062ea53b3045cc0df92d22291c640407be29414b3045cc07452a92391c6404016ef117bb2045cc0b613252191c6404051949570b2045cc0367e3c4f97c640405857056ab1045cc0b900344a97c640406478ec67b1045cc06ba56b8198c6404022b7706ab1045cc0bd27c57d9ac640407b134372b2045cc0d56993799ac6404010d31973b2045cc04034f3e49ac64040f2cddb7db3045cc05776c1e09ac640405d0e057db3045cc046afab6e9ac64040
  bbox:
  - -112.0736049
  - 33.5512667
  - -112.073328
  - 33.551602
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.0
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

# 10000154 — Asbury, Cline R. / Riney B. Salmon House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence

Two-story 1935 Mediterranean Revival, stucco-covered adobe, irregular plan, low multi-level gable roof rounded variegated ceramic tile, wide eaves, recessed multi-light steel casements, two chimneys (north gable + interior west slope), hyphen to smaller wing, balconies with iron rail, shallow tile porches rear. NPS Text fetched cache-first (Photos PDF is a not-digitized stub for
recent listings; photos are embedded in the Text PDF where digitized). Section 7 read.
Mapillary not used.

## Match decision

Chosen GERS `0711a002-ca30-44df-8834-c46ea23a13d9` v1, score 90.0, dist 0.0 m,
area 598 m², Overture height 5.9, name None.
Point-in-footprint / score>=34 with margin over next candidate.
Anchor = footprint ring vertex-mean (-112.07348224, 33.55143399), never the NRHP point [-112.07347198399998, 33.55136734700005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 37.7×24.8 m frame at 86.1°, ranges/roof per evidence.
2. Openings/features: regular bay rhythm on each range wall plane, door clear of window bays.
3. Refinement: porch/tower/chimney/parapet/bands as documented in sculpt.py; accent near-black is dark glass only.

Wall [0.88, 0.8, 0.66, 1] texture stucco; roof [0.62, 0.3, 0.2, 1]. Eave 6.0 m / total 8.2 m.
Gaps/inference flagged in held_reason and evidence; unseen elevations follow documented rhythm.

## Stage 5 (judge fix)

Panelized planes (~1.6 m); openings are flat dark strip panels (sub-panelled, trim backing) on modelled wall planes only — no bbox-wall rows, no bowtie/fan accent windows. Roofs are true intersecting ranges with valley planes (no crossing shards); porches/balconies/dormers attached to/seated on the modelled block; flat roofs inset behind parapets where applicable. Defining fix: irregular multi-level ranges inside footprint (main/wing/hyphen/front projections at distinct levels), valley planes, multi-light casements on principal faces only, balcony attached to main wall with iron rail, rear tile porch attached, chimneys at north gable + west slope. Regression vs stage-3: no evidenced feature deleted (unevidenced items named above removed only); GERS/footprint/anchor unchanged. Identity/evidence caps from JUDGE.md unchanged where noted.

## Judge reviews

# Judge — 10000154 Asbury/Salmon House

Scores: 3/2/2/3/3 = 2.60
Verdict: HELD
Largest discrepancy: bbox rectangle ranges and crossing gable shards replace the irregular multi-level plan; openings are uniform bowties on every bbox wall
footprintProblem: too-big

Evidence (NPS Text, photos in Text; Photos stub): two-storey 1935 Mediterranean Revival, irregular plan, low multi-level gable, wide eaves, stucco adobe, rounded variegated tile, recessed multi-light steel casements, two chimneys, balconies/iron rail, shallow rear tile porches. Front+opposite renders: two oversized intersecting gable masses with pale roof shards crossing the tile planes, no readable hyphen/wing hierarchy, tiny dark bowtie windows in regular rows on all sides including interior/unevidenced walls, balcony slab and columns detached/misplaced at the bbox edge. Chimneys present but not clearly north-gable + west-slope. Palette stucco/tile in README is right; renderer ignores wall TEXTURE so walls read flat pale grey-beige, accent near-black is dark glass only.

Regression/detail: candidate byte-identical to rounds/stage-3.gltf; sculpt.py inspected and matches candidate (not re-run, judge touches JUDGE only). No roofless gap, but roof-plane shards, bbox openings, bowtie accent triangles, porch/balcony offset, and unevidenced all-side windows are regressions in detail. Defining multi-light casements, balconet and tile porch rhythm absent.
Pass bar mean>=3.5, none<3, footprint>=3 not met.

## Re-judge (stage-5, separate agent)

Final scores: 4/3/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: openings remain sparse/small against the recessed multi-light casement rhythm, and the entry panel overlaps the centre window bay
footprintProblem: none

Stage-5 front+opposite vs Section 7: irregular multi-level gable ranges now sit inside the footprint with valley planes and no crossing shards; balcony is attached to the main wall with iron rail, rear tile porch attached, chimneys at north gable/west slope. Sculpt.py openings are flat sub-panelled strip casements (1.3-1.4 m, mull=2) on modelled principal faces with sparse rear windows — regular, no bowties/bbox rows — but render small and the entry overlaps a bay. Stucco/variegated-tile palette in README is right; renderer ignores stucco texture. Regression vs stage-3: shards, bowtie all-side windows and offset balcony removed, no evidenced feature deleted; eave/valley raggedness is painter sorting of panelized planes, not geometry. Candidate == stage-5.

Pass bar mean>=3.5, none<3, footprint>=3 not met.
