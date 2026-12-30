---
nrhp_ref: '11000786'
name: Florence Lake School No. 3
state: north-dakota
county: Burleigh
city: Wing
address: 10 mi. N. of Wing off ND 14
gers_id: f94fe916-a979-460d-96be-af60b03eb897
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Footprint reassigned
  218m and photos not digitized; east windows still irregular/fewer than four large regular openings.
lon: -100.2836575
lat: 47.2722415
eave_height_m: 3.9
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000786.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000786.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000786
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Footprint reassigned
    218m and photos not digitized; east windows still irregular/fewer than four large regular openings.
  sculptor_agent: cf869dd2-712b-4bb8-af83-8eefd02d5f69
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 2
sculpt: sculpt.py
anchor:
  lon: -100.2836575
  lat: 47.2722415
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000dafe9595261259c0eb36a8fdd6a24740dafe9595261259c043e6caa0daa2474015e3fc4d281259c043e6caa0daa2474015e3fc4d281259c0eb36a8fdd6a24740dafe9595261259c0eb36a8fdd6a24740
  bbox:
  - -100.28371
  - 47.272186
  - -100.283605
  - 47.272297
publishable: false
---

# 11000786 — Florence Lake School No. 3

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1-story hip-roofed school box 35x20ft, narrow lap siding, decorative corner pilasters with built-up caps, south entrance vestibule (drop siding) with steep shingled dormer/arch cutout/brackets, single windows E/W (four large east originally), 30in eave overhang, rear shed dependency. Photos not digitized (text only). Sole footprint within 700m, 218m from GIS point, reassigned.

Chosen GERS `f94fe916-a979-460d-96be-af60b03eb897` v4, score 0.0, dist 212.2m,
area 98.0m2, sources ['Microsoft ML Buildings']. Identity: reassigned sole footprint 218m; text-only; held.
Status: held pending judge. Held: reassigned sole footprint 218m from GIS point, photos not digitized; identity held.
Anchor = footprint ring vertex-mean (-100.2836575, 47.2722415), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 3.9m, total 6.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Stage-5 fix (tranche K HELD; candidate = `rounds/stage-5.gltf`): four large east windows restored at regular rhythm, corner pilasters with caps and vestibule brackets added; reassigned footprint / text-only evidence unchanged; documented wall colour now applied as `baseColorFactor` over the near-white texture so renders show it instead of renderer tan/beige. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
