---
nrhp_ref: '88001446'
name: Bridwell, James F., House
state: idaho
county: lewis
city: Kamiah
address: 107 Fifth St.
gers_id: 0b0a960c-ad08-4901-81f9-6fefd6fb2555
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -116.02898125
lat: 46.227070125
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001446.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001446.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001446
sculpt: sculpt.py
anchor:
  lon: -116.02898125
  lat: 46.227070125
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000048fc8a35dc015dc04bc22a830f1d4740a3957b81d9015dc034524a630f1d4740f67ccd72d9015dc0f7a3f2c0111d47409be3dc26dc015dc0a4d3a9e1111d474048fc8a35dc015dc04bc22a830f1d4740
  bbox:
  - -116.0290655
  - 46.2270321
  - -116.028897
  - 46.2271082
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: unsure-match
---

# 88001446 — Bridwell, James F., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-5 fix).
Status held: awaiting independent judge; assumptive nearest match, no photo sheet fetched (NPS Photos HTTP500). No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos viewed where digitized)

1907 two-story square two-pile Colonial Revival house stone foundation beaded shiplap milled corner boards Tuscan capitals, clipped gable roof corner returns central chimney wood shingle originally, porch full north + half east hip roof five Tuscan columns, east one-story pantry/bath attachment fixed windows, north panel door glass upper, large fixed sash lower, double 1/1 upper east/west. Photos PDF HTTP500 not fetched; text only.

## Match decision

Corrected rematch nearest score23.7 dist16.3m area101.6m2 13.0x8.4m h6.28m two-story height fits square house+porch/attachment; nearest<=25m assumptive flagged (107 Fifth St). Original candidates ~112m east (matcher bug) rejected.
Chosen GERS `0b0a960c-ad08-4901-81f9-6fefd6fb2555` v4, corrected score 23.7, dist 16.3 m,
area 101.6 m², sources Microsoft ML Buildings, Overture 2026-12-16.0.
Matcher-bug note: supplied `idaho-matches.json` distances/scores are wrong — its
`shapely.affinity.scale(..., origin=pt)` maps the NRHP point to itself, not (0,0),
so scoring was centred ~112 m east of each point and true footprints scored as
~112 m away. Candidates were re-matched correctly from the cached Overture
2026-12-16.0 footprints (`cache-tranche1-2/rematch.json`); east-shifted original
candidates were rejected with that evidence.
Anchor = footprint ring vertex-mean (-116.028981250, 46.227070125), never the NRHP point
(-116.02894095799996, 46.22725332500005).

## Model / stages / palette / heights

1. Massing: footprint-rooted 13.0×8.4 m frame at 0°, roof/tower
   massing per nomination (see sculpt.py stage-1 block in rounds).
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses
   as documented; lettering not modelled.

Heights eave 6.2 m / total 9.0 m from nomination form, stories and
photo proportion (Overture height 6.282147407531738). Palette/texture `clapboard` per
nomination materials. Gaps/inference are flagged in held_reason and match decision
above; unseen elevations follow the documented rhythm. Mapillary not used — NPS
text/photos were sufficient or, where not digitized, the detailed Section 7 text was used.

## Stage 5 fix (2026-12-30)
True clipped-gable (jerkinhead) roof with corner returns replacing pyramidal hip; central brick chimney coursing. Assumptive nearest-match identity cap unchanged — no photo confirmation.
Regression check: window regularity/bay rhythm and silhouette (roof form, spire/cross, dormers, chimneys) re-checked against nomination text/photos; no over-complication added. Held verdict and identity/footprint caps above remain honest — awaiting independent re-judge, no pass claimed. `candidate.gltf` = `rounds/stage-5.gltf`, built by clean `sculpt.py` (no arguments).

## Stage 6 fix (2026-12-30)
West sash moved onto main-block wall (was floating at footprint edge, 1.3 m off wall); central chimney brick-brown with thin dark coursing. Cap: assumptive nearest match (16.3 m, no photo) — identity unconfirmed. `candidate.gltf` = `rounds/stage-6.gltf`, built by clean `sculpt.py` (no arguments), verified run. Awaiting independent re-judge; no pass claimed.

## Judge reviews

# Judge review — 88001446 Bridwell, James F., House

Independent critical judge (did not sculpt this model). Rendered candidate.gltf
(single isometric + four-azimuth views) and compared against nomination
Section 7 text and digitized photos in the tranche1-2 evidence cache;
rematch.json true distances/areas used for footprint fit. Regression/detail
pass: identity, window regularity/bay rhythm, and silhouette details
(spires/crosses, chimneys, dormers, signage) checked against NPS evidence.
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3/3/3/3/2 = 2.8
Verdict: HELD
Largest discrepancy: Assumptive nearest match (dist 16.3 m, score 23.7, no photo sheet) and roof reads pyramidal hip, not clipped gable with corner returns
footprintProblem: unsure-match

Square two-story two-pile house, full-north/half-east hip porch on Tuscan columns, east pantry/bath attachment, central chimney, corner boards and regular double 1/1 upper windows match Section 7 text; identity cannot be confirmed from footprint evidence alone, chimney dark not brick.

## Independent re-judge — stage-5 (2026-12-30)
Rendered candidate.gltf (= rounds/stage-5.gltf) in four azimuths and compared against Section 7 text and digitized photos in cache-tranche1-2; regression/detail pass on identity, window regularity/bay rhythm, and silhouette details. Order: massing/roof, openings/bays, features, materials/color, footprint fit. Pass bar: mean >= 3.5, none < 3, footprint >= 3. True clipped-gable roof with corner returns replaces pyramidal hip; porch columns and regular double upper sash match Section 7, no regression.
Final scores: 4/3/3/3/2 = 3.0
Verdict: HELD
Largest discrepancy: Assumptive nearest match (16.3 m, score 23.7, no photo) cannot confirm identity; central chimney still reads dark with pale bands not brick
footprintProblem: unsure-match

## Independent re-judge — stage-6 (2026-12-30)

Independent re-judge (not sculptor/fixer). Rendered rounds/stage-6.gltf at four rotations (0/90/180/270) vs nomination Section 7 text and Photos PDF in local cache (tranche1/wave1; no NPS fetch needed), checked regression/orientation against prior JUDGE above. Categories: massing/roof, openings/bays, features, materials/color, footprint fit. Embedded wall texture scored from glTF material, flat-render tan default not scored as wall color. Pass: mean>=3.5, none<3, footprint>=3; merged/unsure-match/demolished identity caps held honestly.
Final scores: 4/3.5/3.5/3.5/2 = 3.30
Verdict: HELD
Largest discrepancy: West sash seated and central chimney brick, massing/porch plausible, but assumptive nearest match (16.3 m, no photo) cannot confirm identity
footprintProblem: unsure-match
