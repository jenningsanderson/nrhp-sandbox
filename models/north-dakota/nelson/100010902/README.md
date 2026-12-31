---
nrhp_ref: '100010902'
name: Ophaug, Nels, Barn
state: north-dakota
county: Nelson
city: McVille
address: 3087 116th Ave NE
gers_id: f9871d1a-678b-4b7c-80b3-0e7422886e73
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Gambrel silhouette
  and white doors/trim improved, but red barn colour does not read (walls render tan) and evidence is
  web-photo only, nomination not digitized; silo omitted outside footprint.
lon: -98.09987125
lat: 47.8581585
eave_height_m: 5.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010902.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010902.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010902
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Gambrel silhouette
    and white doors/trim improved, but red barn colour does not read (walls render tan) and evidence is
    web-photo only, nomination not digitized; silo omitted outside footprint.
  sculptor_agent: a004f02e-0a0b-40c6-be3b-891f32dfb9c2
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -98.09987125
  lat: 47.8581585
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000002e043928618658c06f2f698cd6ed474021567f84618658c0fb1f60addaed47408a22a46e678658c061191bbad9ed4740ae122c0e678658c0d4282499d5ed47402e043928618658c06f2f698cd6ed4740
  bbox:
  - -98.100063
  - 47.858081
  - -98.09968
  - 47.858236
publishable: false
---

# 100010902 — Ophaug, Nels, Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination/SHPO photos where digitized.

## Evidence + match decision

Text and Photos PDFs not digitized (labelled); listed 2024-10-24, Common Farm and Ranch Barns in ND MPS. Web photo summary 2026-12-30: large red gambrel-roof bank barn, white trim, white lower doors, small windows, silo to left, cut into hill; silo outside footprint not modelled. Mapillary panorama search 500m: none. Unverified comment about barn removal not treated as demolition.

Chosen GERS `f9871d1a-678b-4b7c-80b3-0e7422886e73` v4, score 90.0, dist 0.0m,
area 383.1m2, sources ['Microsoft ML Buildings']. Identity: certain: point-in-footprint, 383.1m2 rotated barn rectangle.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-98.09987125, 47.8581585), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.4m, total 8.6m. Bank-barn eave 5.4m, gambrel ridge 8.6m estimated from footprint span and photo summary; no digitized nomination dims.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30; candidate = `rounds/stage-5.gltf`, rendered vs web-photo summary, nomination not digitized): true gambrel silhouette — steep lower slopes, shallow upper gable, red gambrel-profile end walls; white lower door leaves with cross-rails, white corner boards and gambrel-break trim. Silo remains omitted (outside footprint, flagged). Regression check: small-window rhythm kept. Awaiting independent re-judge.
