---
nrhp_ref: '75001299'
name: Chateau de Mores
state: north-dakota
county: Billings
city: Medora
address: SW of Medora on W bank of Little Missouri River
gers_id: f700b4c9-f891-4da0-ab25-f98b97eea558
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Complex-footprint
  principal-house-only cap remains; ell proportions simplified and facade openings still sparse for 26-room
  house.
lon: -103.5347437267
lat: 46.91247232
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001299.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001299.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001299
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Complex-footprint
    principal-house-only cap remains; ell proportions simplified and facade openings still sparse for
    26-room house.
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3.5
  - 4
  - 3
sculpt: sculpt.py
anchor:
  lon: -103.5347437267
  lat: 46.91247232
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f0000007c0bebc63be259c03a05f9d9c87447403d597be937e259c0d012bfbdc67447408b9d3aa036e259c009617f23cb744740a280481a37e259c0f77fc465cb744740d87f9d9b36e259c061e8c715cd7447400e935ff536e259c0af0f4647cd744740eaea8ec536e259c00efed9eacd7447404edb752538e259c0315ef3aace7447406679686938e259c0261296c2cd744740bfbe315f39e259c0c08ea449ce744740a7ef90bd39e259c0ea6fae06cd74474070ea03c93be259c02ba1bb24ce744740b7add2823ce259c00f1eb7a9cb74474010806e1e3de259c075a7e095c97447407c0bebc63be259c03a05f9d9c8744740
  bbox:
  - -103.5349804
  - 46.9123151
  - -103.534583
  - 46.912557
publishable: false
---

# 75001299 — Chateau de Mores

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Two-story frame chateau with one-story ell, grey trim, red shingled gable roof, red window shutters, 26 rooms, massive native clay brick fireplace, long front porch; stable/corral excluded. Section 7 + Photos read/viewed 2026-12-30. Complex modelled as principal house only.

Chosen GERS `f700b4c9-f891-4da0-ab25-f98b97eea558` v3, score 55.0, dist 174.5m,
area 520.3m2, sources ['OpenStreetMap']. Identity: certain by name: polygon-overlap 1.00, name-sim 1.00 'Chateau de Mores', score 55.0, 520.3m2 complex footprint; principal house modelled within it, ell/porch interpreted.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-103.5347437267, 46.91247232), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.4m, total 9.4m. Eave 6.4m two stories; gable ridge total 9.4m from photos.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Red shutters flanking every facade window, ell rear windows and end door, main-block rear/side windows, porch rails and foundation band; ell/porch massing retained. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge; judge scores in JUDGE.md are the stage-3 gate.
