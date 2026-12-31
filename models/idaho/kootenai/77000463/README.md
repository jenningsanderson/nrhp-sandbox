---
nrhp_ref: '77000463'
name: St. Thomas Catholic Church
state: idaho
county: kootenai
city: Coeur d'Alene
address: 919 Indiana Ave.
gers_id: ded3c090-4f94-4999-8efa-7fdaadbb77db
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
  iteration continues
footprintProblem: too-big
identity_confidence: high
lon: -116.773335442
lat: 47.67622315
eave_height_m: 9.0
total_height_m: 22.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77000463.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77000463.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77000463
sculpt: sculpt.py
anchor:
  lon: -116.773335442
  lat: 47.67622315
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000019000000f8d7971183315dc08432e8df89d647402e782c1183315dc043ed6de987d64740ca8745b181315dc043ed6de987d64740ca8745b181315dc007b5dfda89d647400cf3d4d97f315dc09c74b6db89d647400cf3d4d97f315dc049206f0388d6474030e6f8b27e315dc0dedf450488d6474030e6f8b27e315dc0f57700d589d64740fb4564b37e315dc0c36bf2ef8ed64740e48233f87b315dc0582bc9f08ed64740e48233f87b315dc06a9cf28d8dd64740d588aaa976315dc0ff5bc98e8dd64740a0e815aa76315dc0df30766792d64740ab03c53478315dc04a719f6692d64740e0a3593478315dc0cd3b4ed191d64740a9f4b8147c315dc0387c77d091d64740a9f4b8147c315dc07b9f4f8990d64740c560b47d7e315dc0e6df788890d64740c560b47d7e315dc026f7e05a92d64740adbc89c67f315dc026f7e05a92d64740771cf5c67f315dc00eddec0f94d64740e7f9788d82315dc00eddec0f94d647401c9a0d8d82315dc0c1e9b87592d64740c337031283315dc0c1e9b87592d64740f8d7971183315dc08432e8df89d64740
  bbox:
  - -116.7736249
  - 47.6760227
  - -116.7728676
  - 47.6763935
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.7
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.0
  - 2.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 77000463 — St. Thomas Catholic Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (footprint/massing), `stage-2.gltf`
(openings/features), `stage-3.gltf` (materials candidate, = candidate).
No stage-4: the judge gate scores stage 3. Status held: awaiting
independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos viewed)

Romanesque salmon pressed brick church 7800sqft, towers 68/74ft taller spire (OCR 168 read against photo), three round arches Tenino sandstone entry porch, six rectangular stained windows below sandstone round arch on gabled central facade finial cross, corner finials both towers, spire painted galvanized iron. Photo facade from southwest: tall tower SW, short tower NW, front west.

## Match decision

named Saint Thomas merged outline 1159m2 whole church/school/UMC block; church inset east portion front west, west/north fabric demoted low; documented area 725m2.
Anchor = footprint ring vertex-mean (-116.773335442, 47.676223150), never the NRHP point
(-116.77321485899995, 47.675983529000064). Overture 2026-12-16.0, GERS ded3c090-4f94-4999-8efa-7fdaadbb77db v2,
score 47.5, dist 11.7m, area 1159.2m2.
footprintProblem: too-big. Identity confidence: high.

## Model / stages / palette / heights

1. Massing: footprint-rooted form at frame u 0deg (see sculpt.py), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos; plain sash, dark glazing, bars only where documented.
3. Refinement: bands/cornices, chimneys, porch/steps, crosses/awnings as documented; lettering not modelled.

Heights eave 9.0 m / total 22.5 m from nomination form, documented dimensions
and photo proportion (see sculpt.py SPEC note).
Wall [0.67, 0.43, 0.33, 1], roof [0.42, 0.4, 0.38, 1], accent [0.10, 0.14, 0.18, 1], texture brick.
Gaps: merged demoted fabric is neighbouring church/school, not part of model; tower heights from text/photo. Mapillary not used — nomination text/photos were sufficient.

## Stage-5 fix (judge HELD round)

Demoted merged-block slabs shrunk and lowered to 1.2m (west 20x36m/3.35m -> 14x24m/1.2m) so church dominates; tall tower spire rebuilt tall/slender (broach + 3.1m-square shaft to 22.5m), short tower likewise; belfry arches under both spires.
`rounds/stage-5.gltf` = `candidate.gltf` (clean no-args sculpt.py, FOOTPRINTS ring-mean anchor unchanged). Rendered 4 azimuths; no floating parts; plain sash, dark glazing [0.10,0.14,0.18]. Awaiting independent re-judge; JUDGE.md unchanged.

## Judge reviews

Scores: 2/3/2/3.5/2 = 2.50
Verdict: HELD
Largest discrepancy: Tall spire replaced by squat pyramid caps and huge demoted slabs dominate the church
footprintProblem: too-big
Final scores: 2.5/3/2.5/3.5/2 = 2.70
Verdict: HELD
Largest discrepancy: Both spires still squat pyramid caps vs documented 68/74ft towers; demoted merged-block slab remains
footprintProblem: too-big
