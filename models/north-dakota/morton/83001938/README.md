---
nrhp_ref: '83001938'
name: Lewis and Clark Hotel
state: north-dakota
county: Morton
city: Mandan
address: 404 W. Main St.
gers_id: 33359763-dce2-445a-9852-97a21ab2f7ce
status: finished
held_reason: null
lon: -100.8948093333
lat: 46.8260229667
eave_height_m: 15.0
total_height_m: 16.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83001938.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83001938.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83001938
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -100.8948093333
  lat: 46.8260229667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000531fed24473959c01a44b5d2b5694740cbe89150443959c014252191b669474089df5ee3443959c0d06ba285ba69474009b42a78403959c017d0b0bdbb69474074ac9c07413959c0f12fdd7fbf694740316c83c9433959c075cc79c6be6947405a023add433959c03fcd2445bf6947409983fb5c483959c04b677110be694740531fed24473959c01a44b5d2b5694740
  bbox:
  - -100.8950417
  - 46.8258613
  - -100.8945599
  - 46.8261566
publishable: true
---

# 83001938 — Lewis and Clark Hotel

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Four-story brown Hebron brick hotel, 100ft Main St facade, extends 130ft down Third Ave NW, attached 50ft one-story commercial building west; Sullivanesque terra-cotta: projecting cornice above first floor, flower-motif squares, pilasters with stepped capitals, large terra-cotta cornice and parapet pilasters; south ten bays, east thirteen bays, wood double-hung windows divided by vertical muntins, central south entrance with metal canopy, large storefront windows with three-part transoms. Section 7 + Photos read/viewed 2026-12-30.

Chosen GERS `33359763-dce2-445a-9852-97a21ab2f7ce` v1, score 90.0, dist 0.0m,
area 672.5m2, sources ['OpenStreetMap']. Identity: certain: point-in-footprint score 90.0, 672.5m2; 28.5x34.4m vs 100x130ft nomination.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-100.8948093333, 46.8260229667), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 15.0m, total 16.3m. Eave 15.0m four stories; parapet total 16.3m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Terra-cotta pilasters added to the east facade with stepped capitals south, flower-motif squares between floors on both facades, cornice brackets, three-part storefront transoms both facades, entrance canopy supports and fascia. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge; judge scores in JUDGE.md are the stage-3 gate.
