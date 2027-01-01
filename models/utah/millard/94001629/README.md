---
nrhp_ref: '94001629'
name: Van's Hall
state: utah
county: millard
city: Delta
address: 321 W. Main St.
gers_id: db5be333-d0c8-470b-91df-ab88de461ccb
overture_version: 2
status: held
lon: -112.58225725833334
lat: 39.35201661666667
eave_height_m: 7.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94001629.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94001629.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94001629
anchor:
  lon: -112.58225725833334
  lat: 39.35201661666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d00000056968d7340255cc0a52199c40fad4340b39aae273a255cc08db1b8a40fad43403001ae1a3a255cc01926aebe15ad434022c08ea449255cc0543e5f0e16ad4340b7966eb749255cc00b218c440dad4340999a046f48255cc06424d63d0dad434088742e7b48255cc09d7d8a8807ad43402ad489ba45255cc050841e7b07ad4340ad3f78a345255cc07407567a12ad4340722dffc643255cc00ecc1b7112ad43402b6794d343255cc0ac04e67c0cad4340c7f2ae7a40255cc00c0d1f6c0cad434056968d7340255cc0a52199c40fad4340
  bbox:
  - -112.5826243
  - 39.3517908
  - -112.5816714
  - 39.3522356
publishable: false
quality:
  verdict: HELD
  score: 2.0
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
    iteration continues; identity assumptive/provisional — see README match decision
  sculptor_agent: d33a40da-9281-4ff7-86ef-37aa3c1ebca2
  judge_agent: ea213170-0363-432e-b161-6b6da4febee9
  fix_agent: 0387c02b-f1d8-4e99-a0a7-10181f0e3b8d
  rejudge_agent: dbc67290-a055-4582-8984-452454ea90e6
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
held_reason: below judge pass bar (mean 2.0, verdict HELD); ships with quality noted,
  iteration continues; identity assumptive/provisional — see README match decision
footprint_problem: merged
---

# 94001629 — Van's Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.

## Evidence

Two-story stucco-over-concrete-block two-part commercial Van's Hall, phases 1915-1930s, Spanish Colonial Revival facade reworked 1950s, eight square upper windows, belt course sill level, scored stucco/red piers below, six doors + two glass garage doors + display windows storefront, clerestoried dance hall N-S. NPS Text Sec.7 + Photos viewed.

## Match decision

Point-in-footprint score 90 but 2264m2 82x49m merged Main St block row; Van's sculpted in west portion at NRHP point (21x49m strip), identity held, neighbours not modelled.
Anchor = footprint ring vertex-mean (-112.58225725833334, 39.35201661666667), never the NRHP point [-112.58250861399995, 39.35210060000003].
Footprint 2264.0 m2, dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'], name None.
Duplicate-GERS check within tranche: chosen GERS used by this model only (see match note for cross-record candidate flags).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: stucco palette, trim bands, chimneys/belfry/porch/signage forms as documented; lettering not modelled.

Heights: eave 7.2 m, total 8.8 m. Eave 7.2m two stories, clerestory 8.8 from photos; Overture ML 4.4 rejected.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used.

## Stage 5 fix

Facade rebuilt in relief: eight square upper windows, belt course + scored-stucco/red piers, six storefront doors/glass bays, clerestoried hall windows both sides. Merged-block identity held.

## Judge reviews

# Independent judge — 94001629 (millard)

Judge did not sculpt this model. Candidate rendered (both azimuths, same projection as pipeline/render_gltf_png.py) and compared with cache-ut8 nomination photos/Section 7 evidence and building README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (each /5); pass bar mean >= 3.5, no category < 3, footprint fit >= 3.

Scores (each /5):
- Massing/roof: 2/5
- Openings/bays: 2/5
- Features: 2/5
- Materials/color: 2/5
- Footprint fit: 2/5

Final scores: 2/2/2/2/2 = 2.00
Verdict: HELD
Largest discrepancy: Long flat block loses two-part Spanish Colonial facade: eight square upper windows, belt course, six doors, garage/display storefront and clerestory barely register.
footprintProblem: merged (2264 m2 Main St block row; west strip sculpted within)

Fix instructions: Re-root to Van's Hall strip; build scored-stucco/red-pier facade, eight upper windows, belt course, storefront doors/glass and clerestoried hall roof.

## Re-judge (stage 5)

Independent re-judge: candidate.gltf (= rounds/stage-5.gltf) rendered via pipeline/render_gltf_png.py plus opposite azimuth, compared with cache-ut8 nomination photos/Section 7 evidence and README. Scores massing/openings/features/materials/footprint-fit.

Re-judge scores: 2/2/2/2/2 = 2.00
Verdict: HELD
Largest discrepancy: Long blank flat block; eight upper windows/belt course/six doors/clerestory barely register at facade end
footprintProblem: merged (2264 m2 Main St block row; west strip sculpted within)
Regression check / justification: Regression: bowtie/sparse windows, clerestory slab on flat roof, silhouette generic. Merged trace, HELD.
