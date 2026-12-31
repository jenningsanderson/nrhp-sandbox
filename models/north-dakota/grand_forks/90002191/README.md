---
nrhp_ref: '90002191'
name: Avalon Theater
state: north-dakota
county: Grand Forks
city: Larimore
address: 210 Towner Ave.
gers_id: 14d5b79d-682b-4427-8bb7-7adbd8c2c8f2
status: finished
held_reason: null
lon: -97.62420472
lat: 47.90515585
eave_height_m: 8.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90002191.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90002191.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90002191
quality:
  verdict: PASS
  score: 3.8
  footprint_fit: 4
  held_reason: null
  sculptor_agent: 920f5e6b-4ffb-4a4e-a9b2-cd7a81cd0e30
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3.5
  - 4
  - 3.5
  - 4
sculpt: sculpt.py
anchor:
  lon: -97.62420472
  lat: 47.90515585
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000cc519154f06758c0a264cd23daf347406d324f53f06758c017e5e324def34740354f649cf56758c0d6236827def34740ca0e3b9df56758c061a35126daf34740cc519154f06758c0a264cd23daf34740
  bbox:
  - -97.6243661
  - 47.9050946
  - -97.6240433
  - 47.9052171
publishable: true
---

# 90002191 — Avalon Theater

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
(rc 0) and compared with nomination photos where digitized.

## Evidence + match decision

Avalon Theater 2-story Art Deco brick cubic facade, marquee with AVALON sign boards, two small upper windows, ticket booth; photo viewed.

Chosen GERS `14d5b79d-682b-4427-8bb7-7adbd8c2c8f2` v1, area 327.5m2, score 37.6, dist 2.4m, sources ['OpenStreetMap'], evidence ['dist 2.4m'].
Identity: accepted pending judge. Status: finishedPendingJudge.
Anchor = footprint ring vertex-mean (-97.62420472, 47.90515585), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 8.0m, total 8.8m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix (2026-12-30)

Judge-n (stage-4 gate) HELD, mean 3.2: "Cubic theater mass and marquee wedge read, but AVALON sign/ticket booth weak and side X windows invented." Stage-5 fix in `sculpt.py` `refine()`: invented side windows blanked; projecting marquee with sign boards, vertical sign blade, glazed ticket booth, entrance doors and only the two small upper windows on the cubic front (accent now glass). Wall material now carries `baseColorFactor` = WALL over a light pattern texture (flat renderers no longer default the textured wall to beige). `rounds/stage-5.gltf` is hash-identical to `candidate.gltf`. Verdict/scores unchanged pending independent re-judge; county package not rebuilt yet.
