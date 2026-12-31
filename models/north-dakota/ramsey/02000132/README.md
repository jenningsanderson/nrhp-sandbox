---
nrhp_ref: '02000132'
name: Devils Lake Carnegie Library
state: north-dakota
county: Ramsey
city: Devils Lake
address: 623 4th Ave.
gers_id: 962763e0-0d4f-466e-8eb0-9beed604e30e
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Cruciform wings/parapet
  panels/acroteria added but roof slab still dominates and Ionic portico weak.
lon: -98.86072166666666
lat: 48.11455038333333
eave_height_m: 6.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000132.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000132.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000132
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Cruciform wings/parapet
    panels/acroteria added but roof slab still dominates and Ionic portico weak.
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -98.86072166666666
  lat: 48.11455038333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000b88a6ab617b758c0757808e3a70e4840a1342fe216b758c0b63984e0a70e4840951348e416b758c0ab9102b0a60e4840d795e01e15b758c02e14faaaa60e48408497851b15b758c045dac69fa80e484007a74fbc14b758c0b01af09ea80e48407e0860b914b758c026e9f582aa0e4840fbf8951815b758c0bba8cc83aa0e4840725aa61515b758c043b4b16dac0e484030d80ddb16b758c0c031ba72ac0e48405a57bbdc16b758c0ccf91862ab0e484071adf6b017b758c08b389d64ab0e4840b88a6ab617b758c0757808e3a70e4840
  bbox:
  - -98.8608223
  - 48.1144613
  - -98.8606399
  - 48.1146377
publishable: false
---

# 02000132 — Devils Lake Carnegie Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Devils Lake Carnegie Library 1909 Classical Revival 1-story cream brick, cruciform, main block 64.5x47.5ft, faces east, symmetrical facade projecting portico, Roman-arch entrance with keystone, parapet recessed panels stone coping three coquillage acroteria, projecting stone cornice, Ionic pilasters, large double-hung windows stone trim, darker rusticated raised basement. Section 7 read; Photos PDF fetched.

Chosen GERS `962763e0-0d4f-466e-8eb0-9beed604e30e` v2, score 31.4, dist 8.6m,
area 212.9m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: assumptive: nearest footprint 8.6m score 31.4, cruciform library in outline; held.
Status: held pending judge. Held: assumptive nearest <=25m, held.
Anchor = footprint ring vertex-mean (-98.86072166666666, 48.11455038333333), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 6.4m, total 7.4m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Parapet panels/coping, coquillage acroteria, Ionic pilasters and portico weak; roof slab over cruciform plan. Stage-5 fix: cream brick via baseColorFactor, recessed parapet panels with stone coping, three coquillage acroteria, Ionic pilaster capitals, cruciform side wings and Roman-arch entrance. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
