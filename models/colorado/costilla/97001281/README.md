---
nrhp_ref: 97001281
name: Salazar, A.A., House
state: colorado
county: costilla
city: San Luis
address: 603 Main St.
gers_id: ec29173e-ef7b-4662-82a5-e6cca481502a
overture_version: 4
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
lon: -105.42591171666668
lat: 37.202276516666664
eave_height_m: 5.5
total_height_m: 7.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97001281.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97001281.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97001281
sculpt: sculpt.py
anchor:
  lon: -105.42591171666668
  lat: 37.202276516666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000d86bd509435b5ac0b596b844e49942409cc65114435b5ac0096d3997e29942401b67d311405b5ac051059266e299424092b1dafc3f5b5ac0199ea8b6e5994240ba69334e435b5ac0bac381ebe5994240b4644458435b5ac03214c149e4994240d86bd509435b5ac0b596b844e4994240
  bbox:
  - -105.4259854
  - 37.2022217
  - -105.4257805
  - 37.2023291
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 2.5
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 97001281 — Salazar, A.A., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held (pre-judge): no usable nomination evidence; inferred house form; awaiting judge. No judge scores claimed; awaiting independent judge.

## Evidence (none (placeholder))

Nomination Text/Photos cached as 1-page placeholders, no description extracted. A.A. Salazar House 603 Main San Luis, footprint 192m2 18x11.2m ML height4.1m. Two-story adobe/stucco house hip roof porch INFERENCE.

## Match decision

Chosen GERS `ec29173e-ef7b-4662-82a5-e6cca481502a` v4, score 34.2, dist 5.8 m,
area 192.3 m², name None, sources ['Microsoft ML Buildings']. score34.2 dist5.8m.
Anchor = footprint ring vertex-mean (-105.42591171666668, 37.202276516666664), never the NRHP point [-105.42595667799998, 37.202174452000065].

## Model / stages / palette / heights

1. Massing: footprint-rooted 18.0×11.2 m block on footprint axes (u at 177.8°,
   front at +v), hip roof, eave 5.5 m / total 7.5 m.
2. Openings/features: 4 front bays, 2 floor(s), features: porch chimney.
3. Refinement: foundation/belt bands, porch/columns/chimney/dormers/cross/steps
   as documented above; lettering not modelled. Palette wall [0.82, 0.72, 0.58, 1] roof [0.25, 0.24, 0.26, 1],
   texture adobe/stucco. Gaps/inference flagged in held_reason/evidence; unseen
   elevations follow documented rhythm. Mapillary not used.

## Judge reviews

# Judge review — 97001281 Salazar, A.A., House

Independent judge (separate from sculptor), Colorado tranche C, 2026-12-31.
Compared candidate.gltf render (pipeline/render_gltf_png.py, isometric) against
NPS nomination photos in cache-nps and README Section 7 evidence. No NPS text/photos usable.
Categories: massing/roof, openings/bays, features, materials/color, footprint fit.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3. Ship everything
with quality noted either way; below-bar models get fix rounds addressing the
largest discrepancy (regression/detail pass: window regularity, bay rhythm,
silhouette details vs NPS text/photos).

Scores: 2.5/2.5/2.5/2.5/3.5 = 2.70
Verdict: HELD
Largest discrepancy: No usable nomination evidence (placeholder PDFs); two-story adobe/stucco hip-roof house with porch is inference from footprint/ML height only, unverifiable.
footprintProblem: none known; footprint 192m2, form unverified
