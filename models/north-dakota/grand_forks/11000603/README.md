---
nrhp_ref: '11000603'
name: Kegs Drive-In, The
state: north-dakota
county: Grand Forks
city: Grand Forks
address: 901 N. 5th St.
gers_id: d43acb48-24ff-44f0-a8a8-ca52e57e664e
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Twin cone roofs/cupolas
  and counter front read, but barrel structures remain rectangular walls; cedar slats barely legible.
lon: -97.0444494
lat: 47.930153375
eave_height_m: 4.0
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000603.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000603.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000603
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Twin cone roofs/cupolas
    and counter front read, but barrel structures remain rectangular walls; cedar slats barely legible.
  sculptor_agent: tranche-m
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3
  - 3
sculpt: sculpt.py
anchor:
  lon: -97.0444494
  lat: 47.930153375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000140c42d4d84258c0dcb694980cf7474092640c62d64258c0694b677110f74740c19d55b0d74258c0f1cc15ef11f7474043458b22da4258c0f9f719170ef74740140c42d4d84258c0dcb694980cf74740
  bbox:
  - -97.0445639
  - 47.9300719
  - -97.0443349
  - 47.9302348
publishable: false
---

# 11000603 — Kegs Drive-In, The

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

The Kegs Drive-In (1935): two barrel-shaped 2-story wood structures with vertical cedar slats, round steel corn-crib roofs with cupolas, connected by rectangular 2-story wood-frame carhop/counter building, vinyl front/stucco back; Section 7 read, Photos placeholder.

Chosen GERS `d43acb48-24ff-44f0-a8a8-ca52e57e664e` v5, area 134.2m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Identity: assumptive: 134.2m2 footprint at 19.0m on corner lot; no rival of barrel-building scale. Status: held pending judge — assumptive nearest 19.0m, score 21.0.
Anchor = footprint ring vertex-mean (-97.0444494000, 47.9301533750), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.0m, total 6.6m. Principal footprint frame 49.21 degrees.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-m (stage-4 gate) HELD, mean 2.9: "Barrel-shaped cedar-slat structures modelled as blank rectangular walls under twin cones; carhop/counter front absent." Stage-5 fix in `sculpt.py` `refine()`: glazed carhop/counter front with mullions, canopy and sign board, and vertical cedar-slat strips on both barrel fronts. Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
