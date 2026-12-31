---
nrhp_ref: '80002913'
name: Grand Forks County Courthouse
state: north-dakota
county: Grand Forks
city: Grand Forks
address: S. 5th St
gers_id: 2ad42600-d23f-4180-9bfa-f737314c3e34
status: finished
held_reason: null
lon: -97.0296356375
lat: 47.9226987625
eave_height_m: 13.0
total_height_m: 25.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002913.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002913.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002913
quality:
  verdict: PASS
  score: 3.7
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 4
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.0296356375
  lat: 47.9226987625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000effe1df6e74158c0059e205624f64740281fcc37ec4158c074e2bc491df64740b36d07d9e84158c04ce548c219f64740b3171b04e74158c01eaf9bad17f647400839efffe34158c0a285bafe13f64740698f17d2e14158c006e3964517f6474082dab97adf4158c004615dcb1af647402d712e0fe34158c08b1e53d21ef64740effe1df6e74158c0059e205624f64740
  bbox:
  - -97.0300426
  - 47.9224852
  - -97.0292651
  - 47.9229839
publishable: true
---

# 80002913 — Grand Forks County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Grand Forks County Courthouse (1913-14, Buechner & Orth), white limestone Classical Revival, massive cast-iron dome, richly decorated; text + photos viewed (dome photo).

Chosen GERS `2ad42600-d23f-4180-9bfa-f737314c3e34` v1, area 1512.6m2, sources ['OpenStreetMap'].
Identity: certain: point-in named footprint, score 115, 1512.6m2. Status: finished pending judge.
Anchor = footprint ring vertex-mean (-97.0296356375, 47.9226987625), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 13.0m, total 25.0m. Principal footprint frame 50.67 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
