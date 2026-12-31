---
nrhp_ref: '100001786'
name: Beadle House No. 11
state: arizona
county: maricopa
city: Phoenix
address: 4323 E. McDonald Dr.
gers_id: 273be971-b747-4930-ab16-0dccb5b76ecf
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.98818429
lat: 33.52441571
eave_height_m: 3.6
total_height_m: 4.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100001786.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100001786.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100001786
sculpt: sculpt.py
anchor:
  lon: -111.98818429
  lat: 33.52441571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000742502d53fff5bc077a1b94e23c34040a375543541ff5bc05567b5c01ec34040a51133fb3cff5bc09faf592e1bc340408255f5f23bff5bc07380608e1ec340407573f1b73dff5bc01344dd0720c340408121ab5b3dff5bc030293e3e21c34040742502d53fff5bc077a1b94e23c34040
  bbox:
  - -111.988355
  - 33.524267
  - -111.988034
  - 33.524515
publishable: false
footprint_problem: none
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

# 100001786 — Beadle House No. 11

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence

1963 Beadle House No.11, steel post-and-beam, stucco-sheathed wood panel curtain walls, floor-to-ceiling sliding glass, raised platform over desert wash, flat/low roof, pool terrace contributor not modelled. NPS Text fetched cache-first (Photos PDF is a not-digitized stub for
recent listings; photos are embedded in the Text PDF where digitized). Section 7 read.
Mapillary not used.

## Match decision

Chosen GERS `273be971-b747-4930-ab16-0dccb5b76ecf` v2, score 90.0, dist 0.0 m,
area 413 m², Overture height 5.532733917236328, name None.
Point-in-footprint / score>=34 with margin over next candidate.
Anchor = footprint ring vertex-mean (-111.98818429, 33.52441571), never the NRHP point [-111.98816999999997, 33.52436300000005].

## Model / stages / palette / heights

1. Massing: footprint-rooted 17.3×26.9 m frame at 63.3°, ranges/roof per evidence.
2. Openings/features: regular bay rhythm on each range wall plane, door clear of window bays.
3. Refinement: porch/tower/chimney/parapet/bands as documented in sculpt.py; accent near-black is dark glass only.

Wall [0.88, 0.84, 0.76, 1] texture stucco; roof [0.55, 0.52, 0.48, 1]. Eave 3.6 m / total 4.1 m.
Gaps/inference flagged in held_reason and evidence; unseen elevations follow documented rhythm.

## Stage 5 (judge fix)

Panelized planes (~1.6 m); openings are flat dark strip panels (sub-panelled, trim backing) on modelled wall planes only — no bbox-wall rows, no bowtie/fan accent windows. Roofs are true intersecting ranges with valley planes (no crossing shards); porches/balconies/dormers attached to/seated on the modelled block; flat roofs inset behind parapets where applicable. Defining fix: solid bbox box replaced by steel post-and-beam grid + floor-to-ceiling glass curtain panels (dark teal accent) around solid core, raised platform on posts, thin flat roof with beam fascia. Regression vs stage-3: no evidenced feature deleted (unevidenced items named above removed only); GERS/footprint/anchor unchanged. Identity/evidence caps from JUDGE.md unchanged where noted.

## Judge reviews

# Judge — 100001786 Beadle House No. 11

Scores: 3/2/2/2/3 = 2.40
Verdict: HELD
Largest discrepancy: solid bbox box with pale flat slab replaces steel post-and-beam curtain walls and floor-to-ceiling sliding glass
footprintProblem: too-big

Evidence: 1963 Beadle, steel skeletal post-and-beam, stucco wood-panel curtain walls, floor-to-ceiling sliding glass, raised over desert wash, flat/low roof, pool terrace contributor not modelled. Renders front/opposite near-identical: solid pale walls, a few small bowtie/triangle windows, huge pale flat roof slab (trim material, not roof palette), thin platform slab below, columns at bbox corners not a post-and-beam grid. No transparency, no panel rhythm. Wall/roof palette in README muted but rendered roof is pale trim; accent dark glass only in small patches.

Regression/detail: candidate == stage-3. Bbox rectangle exceeds 413m2 footprint, openings on bbox walls, bowties, pale flat roof, defining glass/post-beam/platform-over-wash absent.
Pass bar mean>=3.5, none<3, footprint>=3 not met.

## Re-judge (stage-5, separate agent)

Final scores: 3/4/3/3/3 = 3.20
Verdict: HELD
Largest discrepancy: glass curtain wraps every face uniformly and the solid stucco/wood-panel core barely reads under the oversize flat roof slab
footprintProblem: none

Solid bbox box replaced by steel post-and-beam grid with floor-to-ceiling dark-teal glass curtain panels around a solid core, raised platform on posts, thin flat roof with beam fascia. Openings scored from sculpt.py curtain panels (full-height, regular post rhythm), not painter raggedness. Pool terrace contributor not modelled. Regression vs stage-3: pale slab/bowties/bbox walls removed, defining glass/post-beam/platform now present; curtain uniformity is the remaining simplification. Candidate == stage-5.

Pass bar mean>=3.5, none<3, footprint>=3 not met.
