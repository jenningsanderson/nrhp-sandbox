---
nrhp_ref: '100005264'
name: West Elementary School
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 615 North 25th St.
gers_id: 96551645-7e2f-4cd5-822a-dee3be50fcca
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Certain footprint
  with ribbon/entrance now legible, but generic pancake massing and placeholder evidence cap identity.
lon: -97.0631926562
lat: 47.9258028313
eave_height_m: 4.6
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005264.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005264.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005264
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Certain footprint
    with ribbon/entrance now legible, but generic pancake massing and placeholder evidence cap identity.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 4
sculpt: sculpt.py
anchor:
  lon: -97.0631926562
  lat: 47.9258028313
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000ebdbee8a054458c08594449b88f6474055d40561134458c0379bd88d88f647409795815e134458c0ce6c57e883f64740d3fb2191114458c0f8eb04ea83f64740d3fb2191114458c09354a69883f647403e3c4b90114458c0468f842282f64740290fc1270c4458c0c30c8d2782f64740009013260c4458c0838593347ff64740dd0720b5094458c042c417377ff64740016bd5ae094458c0425f7afb73f6474001857afa084458c0d71e51fc73f647408cd3b59b054458c02a1dacff73f6474092efada3054458c0bd35b05582f647400edaab8f074458c094b6025482f6474002b9c491074458c0aa4885b185f64740c25c4189054458c0688709b485f64740ebdbee8a054458c08594449b88f64740
  bbox:
  - -97.0636828
  - 47.9254145
  - -97.0628379
  - 47.9260439
publishable: false
---

# 100005264 — West Elementary School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Mid-Century Schools MPS: one-story brick flat-roof elementary school, Overture class school, 1 floor. Nomination PDFs placeholders - substitute evidence labelled.

Chosen GERS `96551645-7e2f-4cd5-822a-dee3be50fcca` v4, area 2225.6m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: certain: point-in-footprint, score 90, 2225.6m2, class school. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-97.0631926562, 47.9258028313), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.6m, total 5.1m. Principal footprint frame 0.16 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.7: "Certain footprint but generic pancake: entrance and classroom window rhythm absent; placeholder nomination." Stage-5 fix in `sculpt.py` `refine()`: S classroom ribbon with piers and projecting glazed entrance/canopy on the certain footprint (repeated N). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
