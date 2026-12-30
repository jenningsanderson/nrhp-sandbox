---
nrhp_ref: '14000335'
name: Hotel Brown
state: north-dakota
county: Morton
city: Flasher
address: 202 Main St. N.
gers_id: 11c2b01d-55f0-4d64-aff9-41832ecdc40a
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Text-only: eight
  dormers not all legible (two per visible slope), long-wall windows sparse vs 32x120ft hotel.'
lon: -101.2325495353
lat: 46.4545610765
eave_height_m: 6.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000335.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000335.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000335
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 4
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Text-only: eight
    dormers not all legible (two per visible slope), long-wall windows sparse vs 32x120ft hotel.'
  sculptor_agent: 71275a2d-ff0c-4bcc-9715-6332acd74ee6
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 3
  - 4
sculpt: sculpt.py
anchor:
  lon: -101.2325495353
  lat: 46.4545610765
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000110000009e150786e24e59c0dccbc7ff2e3a4740fc170802e44e59c01e8d43fd2e3a4740c7777302e44e59c0d0effb372f3a47403287eea3e44e59c03b3025372f3a4740672783a3e44e59c089cd6cfc2e3a47405b03006ce54e59c05f4ebffa2e3a47400805a568e54e59c04f93196f2b3a4740596144ecdd4e59c008cdae7b2b3a4740ac5f9fefdd4e59c04d3ff2182f3a4740c9ffe4efde4e59c023c044172f3a47401dfe3ff3de4e59c0f28b5c81323a474010a67224e14e59c09f8d017e323a474087078321e14e59c02fca22032f3a4740da0242ebe14e59c0064b75012f3a4740da0242ebe14e59c0b8ad2d3c2f3a474068757286e24e59c023ee563b2f3a47409e150786e24e59c0dccbc7ff2e3a4740
  bbox:
  - -101.2327528
  - 46.4544505
  - -101.2322951
  - 46.4546663
publishable: false
---

# 14000335 — Hotel Brown

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Two-story Craftsman hotel 32x120ft with 8x24ft shed, hipped roof with four hipped dormers north and four south (1/1 each, west dormer paired), two-story front porch 9x32ft with knee wall and four 18in square pillars, beadboard porch ceilings, double doors with transom, 1968 one-story concrete-block north addition with metal roof. Section 7 read 2026-12-30; Photos PDF not digitized, form from text.

Chosen GERS `11c2b01d-55f0-4d64-aff9-41832ecdc40a` v3, score 90.0, dist 0.0m,
area 549.4m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in-footprint score 90.0, 549.4m2 incl porch/additions; 35.0m length vs 120ft nomination.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-101.2325495353, 46.4545610765), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.8m, total 9.6m. Main eave 6.8m two stories; hipped ridge total 9.6m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Text-only: eight dormers enlarged with hipped pyramid caps, two-story porch knee walls and pillar capitals, east-end windows both floors, concrete-block addition windows, metal-roof ribs and base band. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge; judge scores in JUDGE.md are the stage-3 gate.
