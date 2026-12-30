---
nrhp_ref: '79003729'
name: Old US Post Office
state: north-dakota
county: Williams
city: Williston
address: 322 Main Ave.
gers_id: 59c33284-827c-4010-86c1-35716bdb8e90
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Colossal columns
  read as oversized slabs and entablature overshoots/floats; recessed 5x4 bay window rhythm lost, volume
  inferred in merged footprint.
lon: -103.62516659285714
lat: 48.146750425
eave_height_m: 9.2
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003729.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003729.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003729
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Colossal columns
    read as oversized slabs and entablature overshoots/floats; recessed 5x4 bay window rhythm lost, volume
    inferred in merged footprint.
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 2.5
  - 3
  - 4
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -103.62516659285714
  lat: 48.146750425
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000001d0000002fac76a801e859c033593739d7124840b6ae87e505e859c0ce93c6c3d61248408ceabead05e859c0c4dd0f2ed31248407bca202d04e859c0d5480158d312484034a891f103e859c0d76e168acf1248402753605c05e859c08442a962cf124840b0da464d05e859c0557c8d6ece124840c159a54f06e859c0900a0852ce1248407449303006e859c02646e059cc124840ea31db5f07e859c050977b37cc1248405028fa3207e859c07579ce71c9124840d574e21703e859c06ffe15e8c91248400513245b02e859c0f291393bbe124840fe0a992b03e859c0ab9dbc23be12484004f97e0f03e859c088fb2367bc124840ff10d19e01e859c005a73e90bc124840f90be2a801e859c0a5564e31bd12484030140bd7fee759c09fad8383bd124840839c9c46ffe759c009e8740fbf124840eef0321e00e859c081327cfabe124840477eb38300e859c04daa6c0ec6124840a1f7c61000e859c071242b1ac61248408fd1f01c00e859c00bfd5de9c6124840d666adb200e859c0948444dac61248405945c9f500e859c02704615dcb124840cad2985a00e859c0333c516dcb124840cae9a16c00e859c091e22da1cc124840a63e350301e859c085aa3d91cc1248402fac76a801e859c033593739d7124840
  bbox:
  - -103.6254501
  - 48.1463746
  - -103.6249292
  - 48.1471931
publishable: false
---

# 79003729 — Old US Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

1915 Neoclassical Revival limestone-sheathed brick post office, rectangular two-story five bays wide x four deep, recessed three central facade bays with four colossal Composite columns, pilasters, deeply recessed windows, elaborate entablature with dentils/rosettes/medallions, flat roof. Photo viewed.

Chosen GERS `59c33284-827c-4010-86c1-35716bdb8e90` v2, score 28.7, dist 11.3m,
area 1410.0m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: assumptive: nearest merged footprint 11.3m score 28.7; building volume in north lobe by bay/dimension convergence; held.
Status: held pending judge. Held: assumptive nearest; merged footprint, north-lobe volume modelled, held.
Anchor = footprint ring vertex-mean (-103.62516659285714, 48.146750425), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 9.2m, total 10.2m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Colossal Composite columns enlarged with bases/capitals, projecting entablature with frieze/dentils wrapped to the side elevations, facade pilasters between bays, and triple windows in the recessed central bays; block proportions tightened to 5x4 bays within the merged footprint. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination text/photos in the NPS cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge.
