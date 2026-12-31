---
nrhp_ref: '82001326'
name: Grand Forks Herald
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 120-124 N. 4th St.
gers_id: 854c56c9-cb5c-43c3-b01e-0dd9d78fe807
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Glass-block strips
  added on short end while long elevation in photo remains near-blank with sparse small windows; three-part
  composition weak.
lon: -97.0332224
lat: 47.9258498
eave_height_m: 7.5
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001326.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001326.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001326
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Glass-block strips
    added on short end while long elevation in photo remains near-blank with sparse small windows; three-part
    composition weak.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.0332224
  lat: 47.9258498
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000097dfa19284258c02f675b7281f64740134141ce204258c0daf7f24c79f647401b58d81d1c4258c035b401d880f64740bb6070cd1d4258c0ed4383b982f64740d449b6ba1c4258c0bce7c07284f647402a7dd756224258c05ac7a7b68af64740097dfa19284258c02f675b7281f64740
  bbox:
  - -97.0336976
  - 47.9255768
  - -97.0329661
  - 47.9261082
publishable: false
---

# 82001326 — Grand Forks Herald

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Grand Forks Herald (1931/1949/1959): 2-story flat-roofed brick Art Moderne, three parts forming rectangle; text + photos viewed.

Chosen GERS `854c56c9-cb5c-43c3-b01e-0dd9d78fe807` v1, area 1696.1m2, sources ['OpenStreetMap'].
Identity: certain: point-in named footprint, score 115, 1696.1m2. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-97.0332224000, 47.9258498000), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.5m, total 8.3m. Principal footprint frame -39.45 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.9: "Art Moderne glass-block window strips and three-part composition absent." Stage-5 fix in `sculpt.py` `refine()`: eight tall glass-block strips with mullion bands, three-part pilaster division, raised central parapet and Moderne banding (accent now glass block). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
