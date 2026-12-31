---
nrhp_ref: '73001384'
name: Oxford House
state: north-dakota
county: Grand Forks
city: Grand Forks
address: University of North Dakota campus
gers_id: f27ff9db-c274-43f5-aec7-46c64957f6b6
status: finished
held_reason: null
lon: -97.07417385
lat: 47.9219974625
eave_height_m: 7.0
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001384.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001384.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001384
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.07417385
  lat: 47.9219974625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000387de2a5c04458c00fb56d1805f64740eb3bbf28c14458c039341b1a05f6474014bb6c2ac14458c0da8d3ee603f64740f1715c7cc04458c0b10e91e403f647401bf1097ec04458c0761085e002f647407a2af1cabf4458c04c91d7de02f64740458a5ccbbf4458c0d5bc998702f64740b68a598abf4458c0232ccf2802f647400f1b7629bf4458c06af2391c02f647405180cddebe4458c03497c05202f64740f2608bddbe4458c0c96a042c03f64740b17ad168bc4458c0226e4e2503f64740ff5c3464bc4458c015fcdb0a06f647403a5b4068bd4458c0d33a600d06f647406ffbd467bd4458c02cc8e07206f64740449ec9a3c04458c092031b7c06f64740387de2a5c04458c00fb56d1805f64740
  bbox:
  - -97.0742899
  - 47.9219394
  - -97.0739985
  - 47.9220729
publishable: true
---

# 73001384 — Oxford House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Oxford House (1902) Colonial, 40x50ft, 2 stories + attic, granite/gray pressed brick, white woodwork, Roman Ionic columns extending above 2nd story, portico with balcony/wrought-iron railing; text + photos viewed.

Chosen GERS `f27ff9db-c274-43f5-aec7-46c64957f6b6` v3, area 235.1m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: certain: point-in footprint 235.1m2 (named Gorecki Alumni Center in Overture - later name flagged). Status: finished pending judge.
Anchor = footprint ring vertex-mean (-97.0741738500, 47.9219974625), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.0m, total 10.2m. Principal footprint frame -0.47 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
