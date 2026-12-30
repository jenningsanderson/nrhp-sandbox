---
nrhp_ref: '85002981'
name: Eddy County Courthouse
state: north-dakota
county: Eddy
city: New Rockford
address: 524 Central Ave.
gers_id: 283c9385-bd99-4c2b-ac85-9d8802c99e1e
status: finished
held_reason: null
lon: -99.13447070000001
lat: 47.680417250000005
eave_height_m: 8.6
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002981.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002981.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002981
quality:
  verdict: PASS
  score: 3.7
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: a004f02e-0a0b-40c6-be3b-891f32dfb9c2
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 4
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -99.13447070000001
  lat: 47.680417250000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000005391afa998c858c013c59a8015d747405391afa998c858c04c9d91521ad7474044d14dac9dc858c04c9d91521ad7474044d14dac9dc858c013c59a8015d747405391afa998c858c013c59a8015d74740
  bbox:
  - -99.1346236
  - 47.6803437
  - -99.1343178
  - 47.6804908
publishable: true
---

# 85002981 — Eddy County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination/SHPO photos where digitized.

## Evidence + match decision

1899-1900, two stories above cut-stone basement, brick, hipped roof with four small dormer gables one per side, central lantern tower with pendentive/four-webbed domical vault, multipaned tower windows, nonfunctional oculus each side, paired two-story pilasters bracketing entry, stone course separating base, main-floor tall windows, upper windows with added pane in arched brick surround. Photo from southwest; entrance centered on south front, steps. Section 7 + Photos read/viewed.

Chosen GERS `283c9385-bd99-4c2b-ac85-9d8802c99e1e` v2, score 90.0, dist 0.0m,
area 375.2m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in-footprint, 375.2m2, 22.9x16.3m courthouse block.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-99.13447070000001, 47.680417250000005), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.6m, total 15.2m. Eave 8.6m (basement+2 stories), lantern/dome total 15.2m from photos; Overture height 6.759m is a mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
