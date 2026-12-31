---
nrhp_ref: '85002982'
name: Emmons County Courthouse
state: north-dakota
county: Emmons
city: Linton
address: Fifth St.
gers_id: 69eea802-5f29-4934-b343-ee62cad563ad
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Central entrance
  bay, spandrels and enamel transom improved but remain small; front vertical-strip rhythm still plain
  vs photo, merged complex outline.
lon: -100.23678000999999
lat: 46.26708017
eave_height_m: 8.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002982.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002982.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002982
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Central entrance
    bay, spandrels and enamel transom improved but remain small; front vertical-strip rhythm still plain
    vs photo, merged complex outline.
  sculptor_agent: a004f02e-0a0b-40c6-be3b-891f32dfb9c2
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3.5
sculpt: sculpt.py
anchor:
  lon: -100.23678000999999
  lat: 46.26708017
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000008e812b8f240f59c0ecab06bc27224740e79b7e9a240f59c0f12900c633224740d5b727a3250f59c0c8aa52c433224740bd7559a7250f59c0360cd583382247408cd1dff0270f59c04e4ea37f382247401b75bee9270f59c04cf1023631224740fc0a88ff2a0f59c0cf73fa3031224740c04efbf72a0f59c062f0d53329224740e0b831e2270f59c0742db539292247408099efe0270f59c0da6e27b6272247408e812b8f240f59c0ecab06bc27224740
  bbox:
  - -100.2369994
  - 46.2668369
  - -100.2366064
  - 46.2673497
publishable: false
---

# 85002982 — Emmons County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination/SHPO photos where digitized.

## Evidence + match decision

1934 Art Deco/Moderne, faces east, two-story original + one-story 1983 north addition, local brick, flat roofs, buff Mankato stone trim, main rectangle 134x51ft, rear/west 72x51ft gymnasium-auditorium bay, north addition 38.5x40.5ft connected by 9.5ft vestibule, colored enamel transom over paired panes, thirteen carved stone spandrels. Photo: central raised entrance bay, vertical window strips, parapet. Section 7 + Photos read/viewed.

Chosen GERS `69eea802-5f29-4934-b343-ee62cad563ad` v2, score 90.0, dist 0.0m,
area 1203.7m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in-footprint merged courthouse complex outline 1203.7m2; original+gym+north addition volumes modelled, merged footprint flagged.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-100.23678000999999, 46.26708017), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.6m, total 9.6m. Main eave 8.6m two-story, parapet/entrance bay total 9.6m; Overture height 6.450m mean over merged complex.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30; candidate = `rounds/stage-5.gltf`, rendered vs nomination Photos): central entrance bay projects further with stone cap and stepped parapet, three regular bay window strips, thirteen enlarged carved spandrels with relief insets on a stone band, larger enamel transom with trim frame. Regression check: front vertical-strip rhythm kept even. Awaiting independent re-judge.
