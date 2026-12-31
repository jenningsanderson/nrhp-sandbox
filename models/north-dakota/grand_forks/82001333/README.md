---
nrhp_ref: '82001333'
name: Northern Pacific Depot and Freight House
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 202 N. 3rd St.
gers_id: 8572d0b4-53bc-4a19-ad3c-df8e41dae65d
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Half-timbered Tudor
  cross-gable, platform canopy and depot openings barely read on the long side.
lon: -97.03335548
lat: 47.92712482
eave_height_m: 4.2
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001333.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001333.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001333
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 4
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Half-timbered
    Tudor cross-gable, platform canopy and depot openings barely read on the long side.
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 2.5
  - 3
  - 4
sculpt: sculpt.py
anchor:
  lon: -97.03335548
  lat: 47.92712482
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000007b63ad461b4258c0f8003851a6f64740c8e99040284258c02754cb31b4f64740df0e1eb7294258c01c0ea6bcb1f647405ce8a5bd1c4258c059fb3bdba3f647407b63ad461b4258c0f8003851a6f64740
  bbox:
  - -97.0337961
  - 47.9268755
  - -97.0329148
  - 47.9273741
publishable: false
---

# 82001333 — Northern Pacific Depot and Freight House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

1-story Tudor Revival Northern Pacific depot/freight house, brick stucco half-timbered gables, shingled gable roof, long low platform form, chimney; photo viewed.

Chosen GERS `8572d0b4-53bc-4a19-ad3c-df8e41dae65d` v5, area 808.1m2, score 90.0, dist 0.0m, sources ['OpenStreetMap', 'Microsoft ML Buildings'], evidence ['point-in-footprint', 'dist 0.0m'].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.03335548, 47.92712482), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.2m, total 7.3m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 3.0: "Long gabled depot reads, but half-timbered Tudor gables, platform and regular depot openings are essentially absent." Stage-5 fix in `sculpt.py` `refine()`: half-timbered Tudor gable treatment on the cross wing and both ends, raised platform deck with canopy on posts, and a regular depot rhythm of larger windows alternating with freight doors (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
