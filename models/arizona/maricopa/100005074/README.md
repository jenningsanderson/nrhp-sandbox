---
nrhp_ref: '100005074'
name: McCornack, Colonel Willard H., House
state: arizona
county: maricopa
city: Phoenix
address: 85 North Country Club Dr.
gers_id: 2ba02cc3-b72a-49b8-979f-ce9bf9bf8775
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.06371347
lat: 33.48565905
eave_height_m: 6.0
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005074.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005074.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005074
sculpt: sculpt.py
anchor:
  lon: -112.06371347
  lat: 33.48565905
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001300000036c98ff815045cc0c154336b29be404096d1c8e715045cc0acc8e88024be4040130d52f014045cc07c444c8924be4040130d52f014045cc0359886e123be40400e6abfb513045cc00514eae923be4040f627f1b913045cc0b285200725be40409d103ae812045cc08201840f25be40403e0801f912045cc07383a10e2bbe4040508d976e12045cc07383a10e2bbe4040384bc97212045cc0a8902bf52cbe4040145b41d312045cc0d714c8ec2cbe4040fc1873d712045cc0fab660a92ebe40401a321ea512045cc0fab660a92ebe404002f04fa912045cc09a7add2230be40402c836a8313045cc0cafe791a30be40405b07077b13045cc06c5ed5592dbe4040fbca83f414045cc09be271512dbe40404391eee714045cc091d0967329be404036c98ff815045cc0c154336b29be4040
  bbox:
  - -112.063841
  - 33.48547
  - -112.063625
  - 33.485844
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100005074 — McCornack, Colonel Willard H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence

McCornack House 1929 Spanish/Santa Barbara by Lescher & Mahoney, stucco/adobe/block, fireplaces, stained glass, on Phoenix Country Club fairway. NPS nomination not digitized; listing description used. NPS Text fetched cache-first (Photos PDF is a not-digitized stub for
recent listings; photos are embedded in the Text PDF where digitized). Section 7 read.
Mapillary not used.

## Match decision

Chosen GERS `2ba02cc3-b72a-49b8-979f-ce9bf9bf8775` v2, score 17.1, dist 22.9 m,
area 496 m², Overture height 5.17496919631958, name None.
identity_held reassignment: nearest 184m2 rejected too small; 496m2 large Spanish/Santa Barbara estate house 22.9m chosen by size/style convergence; NPS not digitized
Anchor = footprint ring vertex-mean (-112.06371347, 33.48565905), never the NRHP point [-112.06408799999997, 33.48564300000004].

## Model / stages / palette / heights

1. Massing: footprint-rooted 42.7×19.2 m frame at 82.4°, ranges/roof per evidence.
2. Openings/features: regular bay rhythm on each range wall plane, door clear of window bays.
3. Refinement: porch/tower/chimney/parapet/bands as documented in sculpt.py; accent near-black is dark glass only.

Wall [0.88, 0.8, 0.66, 1] texture stucco; roof [0.62, 0.3, 0.2, 1]. Eave 6.0 m / total 7.9 m.
Gaps/inference flagged in held_reason and evidence; unseen elevations follow documented rhythm.

## Stage 5 (judge fix)

Panelized planes (~1.6 m); openings are flat dark strip panels (sub-panelled, trim backing) on modelled wall planes only — no bbox-wall rows, no bowtie/fan accent windows. Roofs are true intersecting ranges with valley planes (no crossing shards); porches/balconies/dormers attached to/seated on the modelled block; flat roofs inset behind parapets where applicable. Defining fix: tile hip main + lower wing with valley, arched openings, stained-glass entry panels, curved parapet over attached entry porch, chimneys, courtyard wall (identity cap unchanged). Regression vs stage-3: no evidenced feature deleted (unevidenced items named above removed only); GERS/footprint/anchor unchanged. Identity/evidence caps from JUDGE.md unchanged where noted.

## Judge reviews

# Judge — 100005074 McCornack House

Scores: 3/2/2/3/2 = 2.40
Verdict: HELD
Largest discrepancy: reassigned identity caps footprint; Spanish/Santa Barbara estate reads as crossing hip shards with tiny bowtie windows
footprintProblem: none

Evidence honestly substitute: NPS not digitized, listing description — 1929 Spanish/Santa Barbara by Lescher & Mahoney, stucco/adobe/block, fireplaces, stained glass, Country Club fairway estate. Renders: main+secondary red hip roofs with pale shards, long pale bbox walls, tiny bowtie windows both floors, thin porch slab on columns and stepped parapet ticks at bbox edge, chimney shard. No stained glass, arched openings, courtyard/entry hierarchy. Stucco/tile palette plausible; renderer ignores TEXTURE.

Regression/detail: candidate == stage-3. Reassignment (nearest 184m2 rejected, 496m2 at 22.9m chosen) cap, substitute evidence labelled. Bbox openings/bowties, roof shards, porch offset, defining Spanish detail absent.
Pass bar mean>=3.5, none<3, footprint>=3 not met.

## Re-judge (stage-5, separate agent)

Final scores: 3/3/3/3/2 = 2.80
Verdict: HELD
Largest discrepancy: reassigned identity caps footprint; evidence is substitute (NPS not digitized) and hips read low/flat
footprintProblem: none

Tile hip main + lower wing with valley, arched strip openings, stained-glass entry panels, curved parapet over attached entry porch, chimneys, courtyard wall. Stucco/tile palette plausible, texture ignored. Regression vs stage-3: crossing hip shards, bowties and offset porch fixed, no evidenced feature deleted; identity cap unchanged. Candidate == stage-5.

Pass bar mean>=3.5, none<3, footprint>=3 not met.
