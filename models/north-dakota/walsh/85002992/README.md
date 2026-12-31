---
nrhp_ref: '85002992'
name: Walsh County Courthouse
state: north-dakota
county: Walsh
city: Grafton
address: 638 Cooper Ave.
gers_id: 45190c2c-27cb-4f98-b80a-cf72a236b1c3
status: finished
held_reason: null
lon: -97.40459913333332
lat: 48.418476516666665
eave_height_m: 11.5
total_height_m: 12.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002992.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002992.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002992
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -97.40459913333332
  lat: 48.418476516666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000070000008fdc3fbbe85958c04e08c2ba96354840be77e5c4e85958c02999f7938c3548406f1e3d34e25958c09ade0f898c3548407a3f2432e25958c0db519ca38e3548401443cdebe35958c0999020a68e354840d98640e4e35958c0124c35b3963548408fdc3fbbe85958c04e08c2ba96354840
  bbox:
  - -97.4048321
  - 48.4183513
  - -97.4044309
  - 48.4186624
publishable: true
---

# 85002992 — Walsh County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Walsh County Courthouse 1940 Art Deco, 3-story rectangular 73x114ft, Indiana limestone over brick/steel, five bays with central three set back and elevated, flat roof with metal deck, 1-story 1980 rear addition excluded, metal-frame 1/1 windows, recessed fluted pilasters with medallions flanking front door, ornamental spandrels, frieze name (sign board only), marble front-door frame. Section 7 read; Photos PDF fetched.

Chosen GERS `45190c2c-27cb-4f98-b80a-cf72a236b1c3` v2, score 90.0, dist 0.0m,
area 808.6m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in footprint score 90; 73x114ft plan matches 809m2.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-97.40459913333332, 48.418476516666665), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 11.5m, total 12.4m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Central three-bay setback/elevation, fluted pilasters/medallions, spandrels and marble entry barely modelled. Stage-5 fix: raised central three-bay parapet, ornamental spandrel panels between floors, medallion discs flanking entry, marble entry surround and broad entrance steps. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
