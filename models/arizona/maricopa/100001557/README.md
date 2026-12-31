---
nrhp_ref: '100001557'
name: Pemberton, Sarah H., House
state: arizona
county: maricopa
city: Phoenix
address: 1121 N. 2nd St.
gers_id: f86c0349-c2d2-47e6-9b95-898023fbe343
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.06997379
lat: 33.45898748
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001557.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001557.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001557
sculpt: sculpt.py
anchor:
  lon: -112.06997379
  lat: 33.45898748
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000240000006b96708d74045cc097715303cdba40405ad8d30e7f045cc032642b1ecdba4040add62e127f045cc0b1ab240dc9ba40401229722d7f045cc01cec4d0cc9ba4040a7e8482e7f045cc058800063c7ba4040548ec9e27e045cc058800063c7ba4040e94da0e37e045cc012369776c5ba40405a208b7e7e045cc012369776c5ba40404effa3807e045cc08bee6a03c1ba404000d589157f045cc074ac9c07c1ba404060f4cb167f045cc0bed29e37baba4040011d41857e045cc000941a35baba4040603c83867e045cc02a5b7fa6b9ba4040e3aa0da97d045cc0835ec99fb9ba4040848bcba77d045cc0dc195c29baba40405b9f28bf7b045cc0361da622baba4040bbbe6ac07b045cc048a23c98b9ba404080ee70e07a045cc08963b895b9ba404080ee70e07a045cc03018b72cbaba40405c3233d879045cc00699092bbaba4040bc5175d979045cc07121ea99b9ba4040398dfee178045cc0f4a3e194b9ba4040100e51e078045cc07107454ebaba40408dd3105578045cc09b86f24fbaba4040a58ba8e477045cc0acd73e2ebbba404099b2785677045cc08258912cbbba4040b7103f5a77045cc0c3899e4abcba4040b7b41a1277045cc07c7b7ce7bcba4040050d47a176045cc093bd4ae3bcba4040050d47a176045cc05db8bdeebeba404064d0645a76045cc05db8bdeebeba404046729e5676045cc0bbbabe6ac0ba40409acfb9db75045cc026fbe769c0ba4040eebc434074045cc08c25f61accba404089f4369174045cc0b5a4a31cccba40406b96708d74045cc097715303cdba4040
  bbox:
  - -112.0702625
  - 33.4587885
  - -112.0695954
  - 33.4593847
publishable: false
footprint_problem: merged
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
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100001557 — Pemberton, Sarah H., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence

Two-story brick American Foursquare/Prairie, 38x47 ft, low hip roof broad overhang hip dormers front/rear, full-width front porch on four brick piers with open second-floor balcony wood balustrade, exposed brick, raised stuccoed concrete foundation, horizontal water table. NPS Text fetched cache-first (Photos PDF is a not-digitized stub for
recent listings; photos are embedded in the Text PDF where digitized). Section 7 read.
Mapillary not used.

## Match decision

Chosen GERS `f86c0349-c2d2-47e6-9b95-898023fbe343` v2, score 90.0, dist 0.0 m,
area 3375 m², Overture height 10.674613952636719, name Illuminate.
identity_held merged footprint (Illuminate 3375m2); block shrunk to documented 38x47ft offset to NRHP point within merged footprint
Anchor = footprint ring vertex-mean (-112.06997379, 33.45898748), never the NRHP point [-112.06983492999996, 33.459091826000076].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.6×14.3 m frame at 89.7°, ranges/roof per evidence.
2. Openings/features: regular bay rhythm on each range wall plane, door clear of window bays.
3. Refinement: porch/tower/chimney/parapet/bands as documented in sculpt.py; accent near-black is dark glass only.

Wall [0.55, 0.32, 0.24, 1] texture brick; roof [0.35, 0.3, 0.27, 1]. Eave 6.4 m / total 8.6 m.
Gaps/inference flagged in held_reason and evidence; unseen elevations follow documented rhythm.

## Stage 5 (judge fix)

Panelized planes (~1.6 m); openings are flat dark strip panels (sub-panelled, trim backing) on modelled wall planes only — no bbox-wall rows, no bowtie/fan accent windows. Roofs are true intersecting ranges with valley planes (no crossing shards); porches/balconies/dormers attached to/seated on the modelled block; flat roofs inset behind parapets where applicable. Defining fix: documented block kept in merged footprint; full-width porch/balcony attached to front wall on four brick piers with balustrade, hip dormers seated centred on front/rear slopes, foundation/water-table band. Regression vs stage-3: no evidenced feature deleted (unevidenced items named above removed only); GERS/footprint/anchor unchanged. Identity/evidence caps from JUDGE.md unchanged where noted.

## Judge reviews

# Judge — 100001557 Pemberton House

Scores: 3/2/1/3/2 = 2.20
Verdict: HELD
Largest discrepancy: hip dormers float detached beside/above the house and the full-width porch/balcony is offset from the shrunk wall block
footprintProblem: merged

Evidence: two-storey brick Foursquare/Prairie 38x47ft, low hip, broad overhang, hip dormers front/rear, full-width porch on four brick piers, open second-floor balcony wood balustrade, exposed brick, raised stucco foundation, water table. Renders: hip mass roughly right but dormers are detached floating houses at bbox coordinates (0,V) away from the offset wall block; porch/balcony frame sits beside, not against, the front wall; windows bowtie on all sides. Brick TEXTURE/palette in README is correct but renderer ignores texture, so walls read pale stucco, not exposed brick; roof dark grey-brown plausible.

Regression/detail: candidate == stage-3. Merged Illuminate footprint (3375m2) shrunk to documented block caps footprint, footprintProblem merged. Floating dormers/porch are the defining-feature failure; bbox openings, bowties, no brick piers/balustrade readability, foundation/water-table band only.
Pass bar mean>=3.5, none<3, footprint>=3 not met.

## Re-judge (stage-5, separate agent)

Final scores: 4/3/4/4/2 = 3.40
Verdict: HELD
Largest discrepancy: merged Illuminate footprint (3375 m2) caps footprint despite the documented block being modelled
footprintProblem: merged

Documented 38x47 ft block: full-width porch/balcony now attached to the front wall on four brick piers with balustrade, hip dormers seated centred on front/rear slopes, raised foundation/water-table band, exposed-brick palette reads in render. Openings are regular flat strip panels both floors, no bowties. Regression vs stage-3: floating dormers and offset porch/balcony fixed, no evidenced feature deleted; merged-footprint cap unchanged. Candidate == stage-5.

Pass bar mean>=3.5, none<3, footprint>=3 not met.
