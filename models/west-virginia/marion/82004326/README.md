---
nrhp_ref: '82004326'
name: High Gate
state: west-virginia
county: marion
city: Fairmont
address: 801 Fairmont Ave.
gers_id: 766c6afb-02cb-4721-bbb0-422363e0652c
overture_version: 1
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -80.15258701590909
lat: 39.474935068181814
eave_height_m: 8.0
total_height_m: 17.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82004326.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82004326.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82004326
anchor:
  lon: -80.15258701590909
  lat: 39.474935068181814
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000002c000000c2c2499abf0954c0f631d582cdbc434056f54df5bf0954c07910f1c5cdbc4340b6e9190cbf0954c0f45377c0d0bc4340c83d0224bf0954c0954b3ed1d0bc43401b9b1da9be0954c03b42bc64d2bc4340df347d76c00954c0c99a47b4d3bc43408bd761f1c00954c0b863a021d2bc4340c71d2565c10954c071f95976d2bc43406d455156c20954c05ac3fb60cfbc4340904946cec20954c0d19739b8cfbc4340136d7d47c30954c0d29d712bcebc434078edd286c30954c0ccc69459cebc4340e3ce3b04c40954c02b5904b5cebc434042d774f3c30954c08abd61eccebc4340a7e1009fc40954c02b3f5f69cfbc43405f01f15fc50954c062bab5f1ccbc4340fbf664b4c40954c0c138b874ccbc434072135a7bc40954c0671bc92fcdbc4340012d0208c40954c0af850fdbccbc4340a2b19bbec30954c00e6036a6ccbc43405a5e5e25c40954c05688fd54cbbc4340754bbc4dc90954c05ef58079c8bc43400add802ac90954c02381abe1c7bc43409f0f8585c90954c0acda7faec7bc43408183ac5dc90954c07c708802c7bc4340b620a523ca0954c0a7b3ee7ac4bc4340c3ff0c25c90954c02b508bc1c3bc43409f268e97c90954c0de8a694bc2bc4340acac6d8ac70954c0c149e4ccc0bc43401dad6a49c70954c0d89f1fa1c1bc4340dc33a6bbc60954c05693f139c1bc4340dc1f39e3c50954c09cf1c7fec3bc434029893611c70954c0ef0390dac4bc4340eecca909c70954c06c8198dfc4bc43403b394371c70954c0b8a2de9dc6bc4340a857ca32c40954c052bd9069c8bc43408b47f311c20954c053c3c8dcc6bc43402c877192c10954c0db72897ec8bc4340cdf40137c10954c0ed53443cc8bc4340a3bd0ba5c00954c051e56a1acabc4340c7dba568c00954c0813bf5edc9bc434068322dfbbf0954c0c2c82654cbbc434044149337c00954c092729c80cbbc4340c2c2499abf0954c0f631d582cdbc4340
  bbox:
  - -80.1529626
  - 39.4746338
  - -80.152262
  - 39.4752107
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82004326 — High Gate

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (stage-3 = candidate, held pending judge).

## Evidence

Section7: High Gate immense multigabled 2-story, first floor random-range ashlar stone, second/gables stucco between timbers, Indiana limestone doors/windows/grotesques, carved chestnut vergeboards gables/dormers, seven huge chimneys red tile roof, service wing 45deg southwest, east front four lateral gables two dormers, west porte-cochere + four-story octagonal tower. Footprint 1240m2 72x47m merged estate/service - flag merged/oversize; model main multigable block + tower + service wing inside footprint, not full trace.

Cache: `hidden_files/west-virginia-2026-12-31/cache-wv8/82004326-Text.pdf` / `-Photos.pdf` (cache-first, sequential; substitutes labelled above where NPS placeholders).

## Match decision

Top candidate score 90.0, dist 0.0m, area 1240.6m2, name None, evidence ['point-in-footprint', 'dist 0.0m']; flag: merged/oversize estate footprint; partial trace.
Anchor = footprint ring vertex-mean (-80.15258701590909, 39.474935068181814), never the NRHP point [-80.15248635399996, 39.474872133000076].
Footprint 1240.6 m2, dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porch/chimneys/dormers/tower as documented; unseen elevations follow documented rhythm (inference labelled).
3. Materials/refinement: palette/texture (stone), cornice/foundation/floor bands, brackets/parapet as documented; lettering not modelled.

Heights: eave 8.0 m, total 17.0 m. 2 stories steep multigable red tile + 4-story tower.
No Mapillary used. No self-judge; held pending independent judge.

## Stage-5 fix (held, awaiting re-judge)

Rebuilt as multigabled house: four lateral front gables + two rear gables with half-timber stucco (trim/accent) over ashlar first floor, two front dormers, vergeboard/finial approximations, seven huge chimneys (six main ridge + service wing), west porte-cochere on stone piers with half-timber gable, four-story octagonal tower, service wing (documented 45-degree angle not in frame — labelled gap). Merged/oversize estate footprint remains partial trace.

`rounds/stage-5.gltf` is identical to `candidate.gltf`; `sculpt.py` is the clean final script (no arguments, writes candidate). Render regenerated and viewed. Status remains HELD pending independent re-judge; fix agent did not judge. JUDGE.md and county index unchanged.

## Stage-6 fix (held, awaiting re-judge)

Materials differentiation strengthened: darker random-range ashlar first floor with staggered stone-course joints on the front gables and service wing, near-white stucco above with denser dark-brown half-timber studs/rails, stepped diagonal braces and vergeboard steps, limestone sills/lintels. Merged/oversize estate footprint remains partial trace.

`rounds/stage-6.gltf` is identical to `candidate.gltf`; `sculpt.py` is the clean final script (no arguments, writes candidate). Render regenerated and viewed. Status remains HELD pending independent re-judge; fix agent did not judge. JUDGE.md and county index unchanged.

## Judge reviews

# Judge review — 82004326 High Gate

Independent judge (did not sculpt this model). Render, README and sculpt.py
compared against cache-wv8 nomination Text/Photos (Section 7 and photo sheet).
Regression/detail pass included: window regularity, bay rhythm, and silhouette
details checked against NPS text/images; no complexity credited without evidence.

Scores: massing/roof 2.0, openings/bays 2.5, features 2.0, materials/color 2.5, footprint fit 2.0 (mean 2.20)

Final scores: massing/roof 2.0, openings/bays 2.5, features 2.0, materials/color 2.5, footprint fit 2.0 (mean 2.20)

Verdict: **HELD-QUALITY (shipped, noted)** (pass bar mean >=3.5, no category <3, footprint >=3)

## Findings

Red-tile roof and an octagonal tower are present, but render is one long simple gable plus a hipped service volume, not the immense multigabled house in photo/Section 7: four lateral east gables, dormers with carved vergeboards, porte-cochere and seven huge chimneys (model shows four small chimneys) are absent. Uniform stone-like walls miss random-range ashlar first floor vs stucco-and-timber second floor/gables. Footprint is merged/oversize estate/service (1240.6 m2) and only partially traced.

**Largest fix:** Rebuild as multigabled main block with lateral gables/dormers, seven large chimneys, porte-cochere, half-timber/stucco over ashlar; resolve merged footprint.

Final scores: 2.0/2.5/2.0/2.5/2.0 = 2.20
Verdict: HELD
Largest discrepancy: see judge findings above.
footprintProblem: merged

## Re-judge — stage 5 (independent, did not sculpt/fix)

Rebuilt multigabled form with four front gables, seven chimneys, porte-cochere, service wing and four-story octagonal tower now captures High Gate's silhouette and red-tile roof; materials differentiation and footprint fit hold it back. Candidate verified identical to `rounds/stage-5.gltf`; render compared with cache-wv8 nomination Text/Photos and README evidence. Pass bar: mean >=3.5, no category <3, footprint >=3 (massing/openings/features/materials/footprint).

Final scores: 3.5/3.0/3.5/3.0/2.5 = 3.10
Verdict: HELD
Largest discrepancy: merged/oversize 1240.6 m2 estate footprint remains a partial trace, and half-timbering reads as sparse dark banding over a too-uniform tan first floor rather than random-range ashlar below stucco-and-timber.
footprintProblem: merged

## Re-judge — stage 6 (independent, did not sculpt/fix)

Multigabled red-tile form, four front gables, large chimneys, porte-cochere, service wing, four-story octagonal tower, ashlar first floor and dense stucco-and-timber upper floors now capture High Gate against photo/Section 7; merged/oversize estate footprint (1240.6 m2) remains a partial trace and caps the verdict. Candidate verified identical to `rounds/stage-6.gltf`; render compared with cache-wv8 nomination Text/Photos and README evidence. Regression/detail pass: window regularity, bay rhythm and silhouette details checked; no complexity credited without evidence. Pass bar: mean >=3.5, no category <3, footprint >=3 (massing/openings/features/materials/footprint).

Final scores: 3.5/3.0/3.5/3.5/2.5 = 3.20
Verdict: HELD
Largest discrepancy: merged/oversize estate footprint is only partially traced; window openings are small/irregular within the timber framing.
footprintProblem: merged
