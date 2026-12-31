---
nrhp_ref: '96001067'
name: Portal State Bank
state: north-dakota
county: Burke
city: Portal
address: 19 Main St.
gers_id: f7df6ec3-4ced-4f00-a65b-b077cdc02f9d
status: finished
held_reason: null
lon: -102.54887775
lat: 48.9960887
eave_height_m: 5.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001067.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001067.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001067
  photos_digitized: true
quality:
  verdict: PASS
  score: 3.8
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: b65c2662-c0ab-40c0-95c4-14907e0aa88a
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4
  - 3.5
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -102.54887775
  lat: 48.9960887
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e349777c20a359c0d7b738cf7d7f4840d285fd431fa359c0a128756e7f7f48406096d12321a359c070b20ddc817f4840715a4b5c22a359c0a741d13c807f4840e349777c20a359c0d7b738cf7d7f4840
  bbox:
  - -102.5489722
  - 48.9960269
  - -102.5487833
  - 48.9961505
publishable: true
---

# 96001067 — Portal State Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Portal State Bank (c.1903 Classical Revival), 19 Main St, Portal. Section 7 +
Photos #1-2 viewed: rectangular one-story yellow/beige brick, front SE, stepped
parapet hiding slight tar/gravel roof slope, chimney behind parapet NW; front
pediment full width on three sandstone Ionic columns on tall pedestals, corbeled
architrave, frieze carved name (lettering not modelled), dentils, metal
acroteria peak+south corner; large front window 8x5ft5in leaded transom, recessed
entrance transom/sidelights, four sandstone steps, 30in concrete water table;
small top-hinged two-lite window SW and NE sides, rear five-panel door +
double-hung window with grate, jack-arch lintels, stone/concrete foundation.

Chosen GERS `f7df6ec3-4ced-4f00-a65b-b077cdc02f9d` v3, score 35.7, 4.3m from
NRHP point, 91.1m2, sources ['OpenStreetMap']. Identity: certain by form/position: nearest rectangular 7.8x11.8m footprint, front SE per nomination; irregular pentagon NW rejected as neighbouring commercial building, margin noted.
Anchor = footprint ring vertex-mean (-102.54887775, 48.9960887), never the NRHP point.
Status: finished pending judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.4m, total 7.6m. One story eave 5.4m/pediment peak 7.6m from photo. Frame u SE (front +u), v NE.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
