---
nrhp_ref: '10000997'
name: Alkabo School
state: north-dakota
county: Divide
city: Divide
address: North end of Main St
gers_id: 21f86a85-db7a-42cd-9fdf-11e7d171d48e
status: finished
held_reason: null
lon: -103.8869996
lat: 48.86614572857143
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000997.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000997.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000997
quality:
  verdict: PASS
  score: 3.7
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: e410dd0f-afdc-4f06-8dfc-163ca03f4625
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3.5
  - 3.5
  - 3
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -103.8869996
  lat: 48.86614572857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ae06cd53c2f859c0bd0974dcdf6e4840a634513ac7f859c08e29b39cdf6e4840e8dec325c7f859c042c6ede1dc6e48407771d17fc5f859c05f3bbdf7dc6e4840a7f56d77c5f859c08a4ad9d8db6e48402035dc36c2f859c09bb5ca02dc6e4840ae06cd53c2f859c0bd0974dcdf6e4840
  bbox:
  - -103.8871599
  - 48.8660842
  - -103.8868539
  - 48.8662067
publishable: true
---

# 10000997 — Alkabo School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Alkabo School (1933-34), N end Main St, Alkabo. Section 7 read (Photos not digitized): story-and-a-half wood-frame wood-siding school on tall cast-concrete foundation (6.5ft above grade south, gymnasium basement), hipped roof weathered cedar shingles, gabled entry projection ~7ft from main massing with paired entry doors + signboard above, tall classroom windows with 6-pane ventilating sash upper portion. Footprint 22.4x13.5m with south entry notch.
Match: certain: 3.1m, score 61.9, Overture name Alkabo School.
Chosen GERS `21f86a85-db7a-42cd-9fdf-11e7d171d48e` v2, score 61.9, 3.1m from
NRHP point, 259.6m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-103.8869996, 48.86614572857143), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.2m, total 8.6m. Eave 5.2m/ridge 8.6m incl tall foundation; Overture height 25.6m rejected as outlier.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
