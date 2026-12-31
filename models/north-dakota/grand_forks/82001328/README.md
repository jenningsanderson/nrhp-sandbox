---
nrhp_ref: '82001328'
name: Hook and Ladder No. 1 and Hose Co. No. 2
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 215 S. 4th St.
gers_id: ba258cab-c551-43ab-808f-ca864875d1c6
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Apparatus doors
  added on short ends; long side still sparse X windows vs arched side rhythm in photo.
lon: -97.0274423333
lat: 47.9225262667
eave_height_m: 7.5
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001328.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001328.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001328
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Apparatus doors
    added on short ends; long side still sparse X windows vs arched side rhythm in photo.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.0274423333
  lat: 47.9225262667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008938e7f1c54158c0df6124c511f647405abd1ea7c34158c093fe5e0a0ff64740b0b618f2be4158c02416e75e16f64740752b3a48be4158c047d2246717f64740d9469792c04158c0e100440b1af64740142bfe4ac24158c09bd07f6a17f647408938e7f1c54158c0df6124c511f64740
  bbox:
  - -97.0277066
  - 47.922334
  - -97.0272389
  - 47.9226698
publishable: false
---

# 82001328 — Hook and Ladder No. 1 and Hose Co. No. 2

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Hook and Ladder No.1 / Hose Co. No.2 fire station: 2-story flat-roofed rectangular brick, stone trim, 50ft frontage, apparatus doors; text + photos viewed.

Chosen GERS `ba258cab-c551-43ab-808f-ca864875d1c6` v1, area 519.0m2, sources ['OpenStreetMap'].
Identity: certain: point-in footprint, score 90, 519.0m2. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-97.0274423333, 47.9225262667), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.5m, total 8.3m. Principal footprint frame 48.93 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.9: "Apparatus doors and 50ft fire-station front absent; long facade near-blank." Stage-5 fix in `sculpt.py` `refine()`: three large apparatus doors with stone lintel band and upper sash on both short ends, regular S upper sash and cornice. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
