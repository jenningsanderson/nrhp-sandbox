---
nrhp_ref: '100003124'
name: Roman Roads
state: arizona
county: maricopa
city: Phoenix
address: 1691 E Maryland Ave.
gers_id: 851a4432-ea91-4bef-8808-c9ba8dfe907d
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -112.0456514
lat: 33.5304518
eave_height_m: 6.4
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003124.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003124.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003124
sculpt: sculpt.py
anchor:
  lon: -112.0456514
  lat: 33.5304518
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000897b2c7de8025cc085402e71e4c34040897b2c7de8025cc0fa08fce1e7c34040672ac423f1025cc09b00c3f2e7c340404fe8f527f1025cc02638f581e4c34040897b2c7de8025cc085402e71e4c34040
  bbox:
  - -112.045969
  - 33.530409
  - -112.04544
  - 33.530516
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 4.0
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

# 100003124 — Roman Roads

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, judge fix).
Status held: stage-5 fix applied, awaiting independent re-judge.

## Evidence

Roman Roads 1964 Desert Modernism, six two-story flat-roofed slump-block buildings, recessed two-story entries, blue-tinted glass panels, post-and-beam, parapet flat foam roof. NPS Text fetched cache-first (Photos PDF is a not-digitized stub for
recent listings; photos are embedded in the Text PDF where digitized). Section 7 read.
Mapillary not used.

## Match decision

Chosen GERS `851a4432-ea91-4bef-8808-c9ba8dfe907d` v1, score 90.0, dist 0.0 m,
area 569 m², Overture height 6.4, name None.
complex: one of six Roman Roads buildings modelled (matched footprint); arch/fountain entry not in footprint, not modelled
Anchor = footprint ring vertex-mean (-112.04565140, 33.53045180), never the NRHP point [-112.04588299999995, 33.53045400000008].

## Model / stages / palette / heights

1. Massing: footprint-rooted 11.6×49.1 m frame at 89.7°, ranges/roof per evidence.
2. Openings/features: regular bay rhythm on each range wall plane, door clear of window bays.
3. Refinement: porch/tower/chimney/parapet/bands as documented in sculpt.py; accent near-black is dark glass only.

Wall [0.62, 0.6, 0.56, 1] texture ashlar; roof [0.72, 0.7, 0.66, 1]. Eave 6.4 m / total 6.9 m.
Gaps/inference flagged in held_reason and evidence; unseen elevations follow documented rhythm.

## Stage 5 (judge fix)

Panelized planes (~1.6 m); openings are flat dark strip panels (sub-panelled, trim backing) on modelled wall planes only — no bbox-wall rows, no bowtie/fan accent windows. Roofs are true intersecting ranges with valley planes (no crossing shards); porches/balconies/dormers attached to/seated on the modelled block; flat roofs inset behind parapets where applicable. Defining fix: flat roof inset behind parapet, four recessed two-storey entries with deep cantilevered overhangs/posts and blue-tinted glass panels (dark blue accent) flanking doors, regular windows between (one-of-six cap unchanged). Regression vs stage-3: no evidenced feature deleted (unevidenced items named above removed only); GERS/footprint/anchor unchanged. Identity/evidence caps from JUDGE.md unchanged where noted.

## Judge reviews

# Judge — 100003124 Roman Roads (one of six)

Scores: 3/2/2/2/3 = 2.40
Verdict: HELD
Largest discrepancy: one-of-six complex cap; recessed two-storey entries with blue-tinted glass panels are absent under a pale flat roof slab
footprintProblem: complex

Evidence: 1964 Desert Modernism, six two-storey flat-roof slump-block buildings, recessed two-storey entries with deep cantilevered overhang, blue-tinted glass panels flanking doors, post-and-beam, parapet flat foam roof; arch/fountain entry not in footprint. Renders: long flat pale block, pale trim roof slab, clustered bowtie windows on part of each long wall, blank remainder, trim ticks at bbox edge instead of recessed entries. No blue glass (accent near-black), no slump-block texture read (ashlar TEXTURE ignored, walls pale), no overhang rhythm.

Regression/detail: candidate == stage-3. Complex one-of-many cap, footprintProblem complex. Bbox openings/bowties, pale flat roof, defining entry/glass/slump-block absent.
Pass bar mean>=3.5, none<3, footprint>=3 not met.

## Re-judge (stage-5, separate agent)

Final scores: 3/3/4/3/3 = 3.20
Verdict: HELD
Largest discrepancy: one-of-six complex cap; opposite elevation is sparse and the pale inset flat roof dominates
footprintProblem: complex

Flat roof inset behind parapet; four recessed two-storey entries with deep cantilevered overhangs/posts and blue-tinted glass panels flanking doors, regular strip windows between. Blue glass now reads as accent; slump-block texture ignored, walls grey-beige. Arch/fountain entry not in footprint, not modelled. Regression vs stage-3: bowties, pale slab and missing entries fixed, no evidenced feature deleted; complex cap unchanged. Candidate == stage-5.

Pass bar mean>=3.5, none<3, footprint>=3 not met.
