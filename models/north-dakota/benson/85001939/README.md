---
nrhp_ref: '85001939'
name: Pierson Farm
state: north-dakota
county: Benson
city: York
address: 3.5 mi. S of York off US 2
gers_id: 742aa54e-876b-4fe5-9630-7c20935d42b6
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Dark-green upper
  story distinct from roof, dormers and porch tier improved; enclosed-porch six-window rhythm and two-story
  form still only partly read.
lon: -99.5688265
lat: 48.2616905
eave_height_m: 6.1
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001939.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001939.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001939
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Dark-green upper
    story distinct from roof, dormers and porch tier improved; enclosed-porch six-window rhythm and two-story
    form still only partly read.
  sculptor_agent: a004f02e-0a0b-40c6-be3b-891f32dfb9c2
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -99.5688265
  lat: 48.2616905
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000778d2c265e458c07825c9737d2148400778d2c265e458c00c0742b28021484089d4b48b69e458c00c0742b28021484089d4b48b69e458c07825c9737d2148400778d2c265e458c07825c9737d214840
  bbox:
  - -99.568942
  - 48.261641
  - -99.568711
  - 48.26174
publishable: false
---

# 85001939 — Pierson Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination/SHPO photos where digitized.

## Evidence + match decision

1923 catalog house, two-story frame Arts and Crafts, faces east, horizontal lap siding ground floor painted white/aluminum, wood shingles upper/gables dark green, large front porch under sweeping extension of main roof, porch enclosed c.1943-44 with six double-hung windows, four square porch posts originally, central entry/stairs originally, door later south side, dormer, picture window south dining room, full basement. Photos: steep gable roof, east enclosed porch/sunroom, south picture window, white lower/dark upper. Farmhouse only modelled.

Chosen GERS `742aa54e-876b-4fe5-9630-7c20935d42b6` v4, score 90.0, dist 0.0m,
area 188.7m2, sources ['Microsoft ML Buildings']. Identity: certain: point-in-footprint farmhouse, 188.7m2; other farm structures non-significant/not modelled, complex flagged.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-99.5688265, 48.2616905), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.1m, total 9.3m. Eave 6.1m two-story, ridge 9.3m from photos; Overture height 5.008m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30; candidate = `rounds/stage-5.gltf`, rendered vs nomination Photos): two-story form separated — dark-green shingled upper story/gables now distinct from grey-brown roof shingles, white eave trim, larger dormers (south + north), sweeping porch-roof tier, square porch posts. Regression check: six enclosed-porch windows and south picture window kept. Awaiting independent re-judge.
