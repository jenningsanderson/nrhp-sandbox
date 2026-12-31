---
nrhp_ref: 82001875
name: Adams Memorial Building
state: new-hampshire
county: rockingham
city: Derry
address: West Broadway
gers_id: 628df82c-7852-484f-b95f-b36a52faf0ef
overture_version: 2
status: held
lon: -71.328343971
lat: 42.880172824
eave_height_m: 11.0
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001875.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001875.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001875
sculpt: sculpt.py
anchor:
  lon: -71.328343971
  lat: 42.880172824
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000e7c8ca2f03d551c0774b72c0ae7045400fb2d1de05d551c06d7b16dfab704540b610e4a004d551c026796462a9704540bc5aeecc04d551c05cd4dd2ba9704540fe3273dc04d551c0c7b8e2e2a8704540fe3273dc04d551c003eb387ea8704540093d51c804d551c0b695a828a870454092ad2ea704d551c0ecf021f2a77045401b07037404d551c0214c9bbba7704540bca2a53c04d551c004d7cba5a7704540dabb500a04d551c02d5679a7a7704540815ce2c803d551c027518ab1a7704540db06a4b302d551c046e63686a57045406c43c538ffd451c07a49ad41a9704540fa84477600d551c02b8c88bdab704540415f1f4201d551c002f96de3aa704540e7c8ca2f03d551c0774b72c0ae704540
  bbox:
  - -71.3284833
  - 42.8800514
  - -71.3280775
  - 42.880333
publishable: false
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: complex
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001875 — Adams Memorial Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held awaiting independent judge; no judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Flat-roofed brick 2 stories over architectural basement, 3-bay south facade, central projecting pavilion with stilted arch, paired Tuscan columns, granite steps, 2/2 windows + bull's-eyes above, flanking bays broad arched 2nd-floor windows, modillioned cornice, panelled parapet, triangular pediment; east 1-story vestibule/porte-cochere wing; west semicircular 1st-story projection; rear chimney. Photo 1 viewed.

## Match decision

Chosen named 'Adams Memorial Building' 628df82c score115 point-in-footprint 499.7m2. Confident. Chosen GERS `628df82c-7852-484f-b95f-b36a52faf0ef` v2, score 115.0,
dist 0.0 m, area 499.7 m².
Anchor = footprint ring vertex-mean (-71.328343971, 42.880172824), never the NRHP point
(-71.32837144799998, 42.88012832800007).

## Model / stages / heights

1. Massing: footprint-rooted blocks on footprint axes (u at 36.0°), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/steps, shutters/sign band as documented; lettering not modelled.

Heights eave 11.0 m / total 12.4 m from nomination form, story count and
photo proportion. Unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient.

5. Fix round (`rounds/stage-5.gltf`, addressing judge largest discrepancy): East vestibule/porte-cochere reattached at SE corner at small scale (u12-15.4, v-6.8..-3, posts) instead of detached block to v=-13.5, modelled at nomination scale inside footprint front strip; true triangular pediment (gable to front) restored; panelled parapet rim + inset dark flat roof replace pale slab; brick darkened to red-brown.

## Judge reviews

# Judge review — 82001875 Adams Memorial Building
Judge agent: 3934c402-ed37-4f85-840b-fc2da1bf8c3e
Final scores: 2/3/3/2/2 = 2.40
Verdict: HELD
Largest discrepancy: Reattach the east vestibule/porte-cochere at the southeast corner at correct scale and verify footprint axes; restore the triangular pediment.
footprintProblem: complex
Central arched pavilion with paired columns, steps, flanking arched second-floor windows, bull's-eyes and west semicircular projection are present.
East vestibule sits far in front as a detached-looking block, contradicting Photo 1 where it is a small attached wing at the corner.
Triangular pediment/panelled parapet do not read; flat roof slab is pale and oversized.
Brick renders pale tan rather than red-brown brick, despite confident named point-in-footprint match.

## Re-judge after stage 5
Re-judge scores: 3/3/3/3/3 = 3.00
Verdict: HELD
Largest discrepancy: Central pavilion is flush, not projecting, and the reattached vestibule is solid-walled rather than an open porte-cochere; pediment reads undersized.
footprintProblem: complex
Improvement vs prior 2.40: vestibule back at the SE corner at small scale, triangular pediment/parapet rim/inset dark roof restored, brick darkened to red-brown.
No regression vs stage 3. The footprint's huge front strip (v to -13.5) is unmodelled and appears to be forecourt, so footprint fit stays complex despite confident identity.
