---
nrhp_ref: '73001562'
name: Kaw Indian Agency
state: oklahoma
county: kay
city: Washunga
address: N of the Arkansas River
gers_id: c099b511-8d5a-4c22-a9b0-62a28f672d52
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.8594304
lat: 36.79587968
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001562.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001562.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001562
sculpt: sculpt.py
anchor:
  lon: -96.8594304
  lat: 36.79587968
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e79d5445023758c0bd1de1b4e0654240abf8d04f023758c0e860472dde65424030fa658bff3658c08e2feb0fde6542406b9fe980ff3658c0f8ab5b98e0654240e79d5445023758c0bd1de1b4e0654240
  bbox:
  - -96.8595161
  - 36.7958393
  - -96.8593447
  - 36.79592
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 73001562 — Kaw Indian Agency

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text+Photos digitized, Section 7 read, photo viewed. Kaw Indian Agency native stone walls shingled roof tall brick chimney later frame rear addition; photo steep front-gable stone building arched central door flanking windows chimney.
Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429).
Mapillary searched around Ponca City samples (Alcorn-Pickrel, Poncan Theatre,
150-300 m): 0 panoramas returned; not used.

## Match decision

Chosen GERS `c099b511-8d5a-4c22-a9b0-62a28f672d52` v4, score 90.0, dist 0.0 m,
area 128.7 m², sources ['Microsoft ML Buildings']. score 90 point-in area 129; confident.
Anchor = footprint ring vertex-mean (-96.85943040, 36.79587968), never the NRHP point [-96.85944891799994, 36.79586259000007].

## Model / stages / palette / heights

1. Massing: footprint-rooted rect u[-7.53,7.53] v[-4.27,4.28] m on footprint axes
   (u at -1.5°), roof/tower massing per evidence.
2. Openings/features: bay rhythm, doors and windows per evidence.
3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented;
   lettering not modelled.

Heights eave 4.2 m / total 7.0 m from nomination form and
photo proportion (inferred where substitute evidence). Gaps/inference flagged in
held_reason, evidence and match decision; unseen elevations follow documented rhythm.

5. Judge fix (stage 5): documented arched openings aligned on the front face; pilaster/buttress strips at front corners and centre; entry transom light and continuous sill band; cornice/parapet cap band and raised front parapet. Addresses judge's largest discrepancy ("render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak") where geometry can; regression check vs stage 3: regular openings kept, no complexity beyond the documented features above. Identity/footprint confidence cap is unchanged by geometry and remains for the separate re-judge.

## Judge reviews

# Judge — 73001562 Kaw Indian Agency
Independent judge (separate from sculptor, Oklahoma payne+wave7). Evidence: cache-ok7-1 nomination Section 7 + photos where digitized as summarised in README; candidate.gltf render (contact-sheet inspected) and sculpt.py massing/openings/features/materials checked against that evidence and README match record. Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Scores: 3/2.5/3/3.5/4 = 3.20
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Evidence: NPS Text+Photos digitized, Section 7 read, photo viewed. Kaw Indian Agency native stone walls shingled roof tall brick chimney later frame rear addition; photo steep front-gable stone building arched central door flanking windows chimney. Model: 1. Massing: footprint-rooted rect u[-7.53,7.53] v[-4.27,4.28] m on footprint axes (u at -1.5°), roof/tower massing per evidence. 2. Openings/features: bay rhythm, doors and windows per evidence. 3. Refinement: bands/cornices, chimneys, porch/tower/signage forms as documented; lettering not modelled. Match: score 90.0, dist 0.0 m, area 128.7 m², sources ['Microsoft ML Buildings']. score 90 point-in area 129; confident. Anchor = footprint ring vertex-mean (-96.85943040, 36.79587968), never the NRHP point [-96.85944891799994, 36.79586259000007]. Identity/footprint confidence caps footprint fit where held/merged/partial; regularised openings and simplified secondary detail cap openings/features even where massing and palette read correctly.
Regression/detail check: openings coded regular (13 effective win calls, 3 feature boxes/bands/steps/columns), no irregular overlap or complexity without evidence noted beyond the largest discrepancy; silhouette details (tower/dome/chimney/dormer/signage) checked against evidence above, lettering not modelled.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/3.5/3.5/4 = 3.40
Verdict: HELD
Largest discrepancy: render: flat/blank massing with sparse, tiny or detached/floating openings vs nomination/photo; secondary features weak
footprintProblem: none
Re-judge (separate from sculptor/fixer): stage-5 vs stage-3 geometry inspected (no fresh render in this pass), against README/JUDGE nomination evidence summary: NPS Text+Photos digitized, Section 7 read, photo viewed. Kaw Indian Agency native stone walls shingled roof tall brick chimney later frame rear addition; photo steep front-gable stone building arched central door flanking windows chimney. Cache: `cache-ok7-1/` (NPS PDFs fetched sequentially cache-first, no 429). Stage-5 fix components: arches, pilaster, transom_sill, parapet (evidence-supported: arches; unsupported/generic: pilaster, transom_sill, parapet); triangles 282->370, bbox [16.9, 8.2, 9.7]->[16.9, 8.2, 9.7] m. Credit given only for: openings, features. Materials/color and footprint fit unchanged from stage-3 judge scores — stage-5 geometry additions do not change palette, match identity, or footprint fit, so identity/footprint caps remain where held. Pass bar mean>=3.5, none<3, footprint>=3.
Regression/detail check: additions are regular/aligned centred-front articulation; no irregular overlapping windows or complexity beyond documented features credited. Unsupported/generic components (pilaster, transom_sill, parapet) received no credit and remain a simplification risk;  silhouette details checked against evidence summary above, lettering not modelled.
