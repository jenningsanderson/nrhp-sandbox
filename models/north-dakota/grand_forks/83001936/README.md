---
nrhp_ref: '83001936'
name: Grand Forks Woolen Mills
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 301 N. 3rd St.
gers_id: 769f2da0-6e6d-47f3-9636-3b7e3d464bad
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Front face windows
  overlap into irregular doubles with a stray blue band; loading doors schematic.
lon: -97.0345371
lat: 47.9272006
eave_height_m: 12.0
total_height_m: 12.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001936.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001936.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001936
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Front face windows
    overlap into irregular doubles with a stray blue band; loading doors schematic.
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -97.0345371
  lat: 47.9272006
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000f63988e7364258c06263038ea9f64740fe7e315b324258c0585aa1a3b0f64740df45a9ce344258c08071ba76b3f64740d700005b394258c08a7a1c61acf64740f63988e7364258c06263038ea9f64740
  bbox:
  - -97.0347507
  - 47.9270494
  - -97.0343235
  - 47.9273518
publishable: false
---

# 83001936 — Grand Forks Woolen Mills

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

Grand Forks Woolen Mills commercial vernacular brick flat roof front3 side7 bays, 3-4 story mill, loading doors, parapet; photo viewed.

Chosen GERS `769f2da0-6e6d-47f3-9636-3b7e3d464bad` v2, area 467.5m2, score 34.8, dist 5.2m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['dist 5.2m'].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.0345371, 47.9272006), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 12.0m, total 12.7m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 2.8: "Long mill mass reads, but only 3 columns of arched X windows vs many rectangular bays; loading doors absent and brick wall palette is tan." Stage-5 fix in `sculpt.py` `refine()`: wall palette corrected from tan to brick red, seven-bay side and three-bay end given three regular rows of larger rectangular mill windows, ground loading doors, parapet band and raised corner block (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
