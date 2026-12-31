---
nrhp_ref: '82003717'
name: Stine Building
state: oklahoma
county: woods
city: Alva
address: 601 Barnes St.
gers_id: 5ac2ae16-6e76-40e7-9973-3e97142979e6
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues; awaiting judge; identity_held merged duplicate GERS with Branson,
  east sub-block inferred
lon: -98.66740788
lat: 36.8033452
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003717.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003717.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003717
sculpt: sculpt.py
anchor:
  lon: -98.66740788
  lat: 36.8033452
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000efbb3324b8aa58c0999aa9b5d5664240d90f0c7bb5aa58c06f1bfcb3d5664240cdee247db5aa58c0c0bcb66dce6642404d0e44bbafaa58c0d8fe8469ce664240f90fe9b7afaa58c0b3f798fedb66424094675e0ebbaa58c0efb32506dc66424088467710bbaa58c023b836f9d2664240a1bc8fa3b9aa58c08ef85ff8d26642406b1cfba3b9aa58c0e877abf8d06642404edb7525b8aa58c054b8d4f7d0664240efbb3324b8aa58c0999aa9b5d5664240
  bbox:
  - -98.6676675
  - 36.8031742
  - -98.666975
  - 36.8035896
publishable: false
footprint_problem: merged
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues; awaiting judge; identity_held merged duplicate GERS with
    Branson, east sub-block inferred
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82003717 — Stine Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was judge review, no geometry).
Stage 5 (fix round): paired upper windows E / tripled N with stone panels, pilasters, angled corner door by Doric column, centre stair entry, deepened brick + dark glass; addressing judge largest discrepancy. Footprint/identity flags unchanged.
Status held: below judge pass bar (stage-3 scores 3/2/2/2/2 = 2.2, HELD); stage-5 fix done, awaiting re-judge. No new judge scores claimed.

## Evidence

Section 7 read; Photos PDF viewed (NE and SE views 1981). 1906 two-storey solid-brick Stine Building 50x140ft corner site, ground-floor commercial fronts divided by pilasters, centre Barnes St stair to second floor (Elks Lodge), low balustrade-like bracketed brick parapet, projecting brick courses between floors, paired second-floor windows (tripled facing Barnes) with sunken horizontal panels above and white stone lintels, single Doric column at angled corner entrance.

## Match decision

Chosen GERS `5ac2ae16-6e76-40e7-9973-3e97142979e6` v4, score 90.0, dist 0.0 m,
area 2282.7 m², sources Microsoft ML Buildings. score 90 point-in 2283m2 merged block shared with Branson Building; documented 15.2x42.7m modelled as east sub-block at NRHP point, merged mass excluded, identity_held duplicate GERS.
Anchor = footprint ring vertex-mean (-98.66740788, 36.80334520), never the NRHP point
(-98.66709259499999, 36.803409231000046).

## Model / stages / palette / heights

1. Massing: footprint-rooted block(s) on footprint axes (u at 0°,
   u 23.0..38.5 m, v -16.0..27.0 m), roof form per nomination/photos.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, pilasters/columns, chimneys, porch/canopy/sign
   boards as documented; lettering not modelled.

Heights eave 7.6 m / total 8.4 m from nomination form and photo
proportion. Palette WALL [0.46, 0.24, 0.17, 1] (deepened stage-5) / ROOF [0.32, 0.3, 0.29, 1] / ACCENT [0.15, 0.19, 0.24, 1] (dark glass, stage-5),
texture brick. Gaps/inference flagged in held_reason and evidence above;
unseen elevations follow the documented rhythm. Mapillary not used.

## Judge reviews

# Judge — 82003717 Stine Building
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-3, img nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 3/2/2/2/2 = 2.2
Verdict: HELD
Largest discrepancy: merged block 2283m2 shared with Branson, duplicate GERS identity_held; east sub-block modelled but bracketed parapet, angled corner Doric column and paired/tripled windows barely read
footprintProblem: merged
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Long two-storey brick commercial mass 50x140ft proportion present, ground fronts/pilasters coded, but solid brick renders pale and second-floor rhythm sparse.
Regression/detail check: Windows regular sparse, no spurious dormers/chimney; parapet/column detail missing.

## Re-judge (stage-5 fix, separate judge)
Final scores: 3/3/2.5/3/2 = 2.70
Verdict: HELD
Largest discrepancy: merged block 2283m2 shared with Branson, duplicate GERS identity_held; east sub-block modelled but bracketed parapet, angled corner Doric column and paired/tripled windows barely read
footprintProblem: merged
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (Stage 5 (fix round): paired upper windows E / tripled N with stone panels, pilasters, angled corner door by Doric column, centre stair entry, deepened brick + dark glass; addressing judge largest disc…). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
