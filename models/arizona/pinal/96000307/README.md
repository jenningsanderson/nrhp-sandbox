---
nrhp_ref: '96000307'
name: Kannally Ranch
state: arizona
county: pinal
city: Oracle
address: Mt. Lemmon Hwy, E of Oracle
gers_id: 9f394474-363d-4d97-af0f-84e44e09bcd6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
lon: -110.7336228
lat: 32.6096695
eave_height_m: 5.5
total_height_m: 7.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000307.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000307.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000307
sculpt: sculpt.py
anchor:
  lon: -110.7336228
  lat: 32.6096695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f00000059b85109f4ae5bc02cc8e072064e404024bf34fbf2ae5bc0034f6be4044e40400d970b4bf2ae5bc0b5f3a21b064e4040300e2e1df3ae5bc0bb963556074e404037ffaf3af2ae5bc00dbd6a0a094e404072fdbb3ef3ae5bc078c949720a4e40405415bfcef2ae5bc0a15c644c0b4e4040d766086cf3ae5bc0e8363c180c4e404024d63d0df3ae5bc06b9f8ec70c4e4040599eacbdf4ae5bc0466117450f4e404041e378f4f5ae5bc0a6892df30c4e404006442d72f4ae5bc0dd32969f0a4e404082d5a24ff5ae5bc0ae861ff7084e4040ee320dd4f3ae5bc04494e5da064e404059b85109f4ae5bc02cc8e072064e4040
  bbox:
  - -110.7337619
  - 32.6095243
  - -110.7335345
  - 32.609841
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 2.0
  - 3.0
  - 2.0
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 96000307 — Kannally Ranch

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: awaiting re-judge after stage-5 fix; judge stage-3 scores in JUDGE.md, no final scores claimed.

## Evidence

Kannally Ranch House 1929, Section 7 + photos: two-story mud-adobe Spanish Colonial Revival, light sand stucco, asymmetrical facades, multi-level intersecting gable roof red mission tile, central square tower with hip roof on front elevation, wood cornices, brick chimneys, entry porch at upper east level, lower floor emerging on sloping grade, wood shutters with wrought-iron hardware.

## Match decision

Chosen GERS `9f394474-363d-4d97-af0f-84e44e09bcd6` v2, score 51.8, dist 8.8 m,
area 336 m², sources OpenStreetMap, Microsoft ML Buildings, margin 36.6 over next
candidate (score 15.2, 16 m²).
awaiting judge; complex multi-level plan simplified to intersecting-gable blocks on footprint decomposition. Anchor = footprint ring vertex-mean (-110.7336228, 32.6096695), never the NRHP point
(-110.73367624699995, 32.60949000000005).

## Model / stages / palette / heights

1. Massing: footprint-rooted sub-rectangles on footprint axes (u at -41.0°,
   modelled extent 30.9×19.8 m, front -v), roof form per evidence;
   cross-gables kept as intersecting gables where documented.
2. Openings/features: bay rhythm, doors and windows on the modelled walls
   (never bounding-box walls), porch/veranda attached to its wall where documented.
3. Refinement: documented defining features (porch piers/columns, tower, sign
   band, awnings, chimneys/dormers only where evidenced), bands and steps.

Palette wall [0.9, 0.84, 0.72, 1] / roof [0.68, 0.36, 0.24, 1] / accent [0.24, 0.36, 0.3, 1], texture stucco,
from the documented materials above (not generic tan). Heights eave 5.5 m /
total 8.6 m from nomination form, photo proportion and Overture height
3.663588047027588. Gaps/inference flagged in held_reason; unseen elevations follow the
documented rhythm. Mapillary not used — NPS text/photos (inventory form in the
Photos PDF where Text is not digitized) were sufficient.
5. Stage-5 fix (az4-3, addressing judge largest discrepancy): lowered intersecting gable pitches, central tower raised above all roofs on front with hip cap/cornice, dense two-level openings, shutters, brick chimneys, upper entry porch on grade plinth. Regression check vs stage-3: openings regular and on modelled walls only, no added complexity without evidence; documented features retained/enlarged, overscale merged mass removed where flagged.

## Judge reviews

# Judge review — 96000307 Kannally Ranch

Independent judge (did not sculpt this model). Evidence: nomination Text Section 7/description + Photos PDF from cache-az4-3, candidate.gltf render via pipeline/render_gltf_png.py, README evidence/match decision and sculpt.py feature calls. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar: mean>=3.5, none<3, footprint>=3.

Scores: 2/2/2/4/3 = 2.60
Verdict: HELD
Largest discrepancy: multi-level intersecting gables exaggerated into steep disjoint roof masses; central square tower with hip roof and entry porch not legible
footprintProblem: complex

## Critique
Light sand stucco and red mission tile palette are apt and footprint 336 m2 (score 51.8) is defensible, but render massing does not match the asymmetrical two-story house emerging on sloping grade in photos: shutters, wood cornices, brick chimneys and upper east entry are sparse/token, lower floor/grade relationship lost.

## Regression / detail check
Openings sparse/irregular; silhouette over-steep gables, tower missing as silhouette feature, chimneys token, no signage expected.

## Re-judge stage-5 (separate critical judge, batch B)

Judge did not sculpt/fix this model. Evidence: nomination Section 7/inventory form + photos from cache-az4-2/cache-az4-3 (Text not digitized where stated in README), candidate.gltf render (= rounds/stage-5.gltf, hash-verified) compared with rounds/stage-3.gltf, README palette/match record. Renderer is tan/texture-blind, so materials scored from palette/README. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5). Pass bar mean>=3.5, none<3, footprint>=3.

Final scores: 2/3/2/4/3 = 2.80
Verdict: HELD
Largest discrepancy: multi-level intersecting gables still exaggerated into steep disjoint roof masses; central square tower with hip roof, upper entry porch and sloping-grade lower floor not legible
footprintProblem: complex

### Critique
Light sand stucco/red mission tile palette apt, denser two-level openings/shutters/chimneys added, footprint 336 m2 (score 51.8) defensible. Asymmetrical facades, wood cornices and grade relationship in photos remain unresolved; tower is small centre block, not silhouette feature.

### Regression / detail check
Regression/detail: windows/shutters/tower added with evidence, nothing deleted, but roof complexity remains unevidenced in pitch/disjointness. Chimneys token, porch fragmented; no signage/dormer expected.
