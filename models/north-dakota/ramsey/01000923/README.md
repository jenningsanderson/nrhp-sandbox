---
nrhp_ref: 01000923
name: Devils Lake Masonic Temple
state: north-dakota
county: Ramsey
city: Devils Lake
address: 403 Sixth St.
gers_id: 4ee06a0d-8bae-4d8b-8612-2768045ff461
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Buff brick/belt
  course/nine-bay rhythm improved; shallow gable on flat roof and pedimented portico still cramped/weak.
lon: -98.86008047777779
lat: 48.11404051111111
eave_height_m: 10.5
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000923.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000923.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000923
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Buff brick/belt
    course/nine-bay rhythm improved; shallow gable on flat roof and pedimented portico still cramped/weak.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -98.86008047777779
  lat: 48.11404051111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000a0000001d1cec4d0cb758c0c4c25ac6970e48407d3b2e4f0cb758c0425a0817970e4840e895fc990bb758c0831b8414970e484054f0cae40ab758c0599cd612970e4840f4d088e30ab758c0dc0429c2970e484013d9621209b758c05f8720bd970e4840ae9d280909b758c0dfc325c79d0e4840cf4a5af10db758c02cbd91d49d0e4840348694fa0db758c0ac808cca970e48401d1cec4d0cb758c0c4c25ac6970e4840
  bbox:
  - -98.8602282
  - 48.1139854
  - -98.8599265
  - 48.1141916
publishable: false
---

# 01000923 — Devils Lake Masonic Temple

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Devils Lake Masonic Temple 1916 Classical Revival, main block 70ft N-S x 80ft E-W, buff pressed brick, Bedford limestone trim, raised basement+2-story section+cornice, rusticated darker foundation with stone belt course, south facade 9 bays center 3 in pedimented extension/portico, shallow gable roof centered on flat rubber roof, faces south. Section 7 read; Photos PDF fetched.

Chosen GERS `4ee06a0d-8bae-4d8b-8612-2768045ff461` v2, score 0.0, dist 3738.9m,
area 468.3m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: reassigned: 468m2 23x24m footprint at 403 Sixth St/4th Ave matches 70x80ft temple; GIS point erroneous; held.
Status: held pending judge. Held: reassignment at true address (GIS point ~3.7km east), held.
Anchor = footprint ring vertex-mean (-98.86008047777779, 48.11404051111111), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 10.5m, total 12.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Nine-bay south facade, pedimented center portico, limestone trim and shallow gable on flat roof weak; buff brick beige. Stage-5 fix: buff brick via baseColorFactor, shallow gable centred on flat roof, limestone belt course and rusticated base, portico entablature, dentil brackets and nine-bay upper rhythm. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
