---
nrhp_ref: '78001993'
name: US Post Office and Courthouse
state: north-dakota
county: Ramsey
city: Devils Lake
address: 502 4th St.
gers_id: 14db5235-4972-422c-ae37-95926835b414
status: finished
held_reason: null
lon: -98.858559775
lat: 48.11153365625
eave_height_m: 12.5
total_height_m: 15.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001993.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001993.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001993
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: d1580424-490f-4f8c-bdc4-9753bef1d111
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3.5
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -98.858559775
  lat: 48.11153365625
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000011000000180edf1df4b658c01ca732d6480e4840e26d4a1ef4b658c0db899290480e4840475e317ef5b658c02e88ed93480e48404d7a2986f5b658c09c7e9aa4430e4840fa505898f4b658c0dd3f16a2430e484059709a99f4b658c073eb7fca420e4840b56be7a0f0b658c0e43098bf420e4840554ca59ff0b658c04f852e97430e4840cd542d8eefb658c0fb86d393430e4840c7383586efb658c08e902683480e48406153e751f1b658c00b0e2f88480e484096f37b51f1b658c0e1eaa5ce480e48400d0dd5def1b658c00a6a53d0480e484043ad69def1b658c02e403624490e484036b45c91f3b658c016fe6728490e48400014c891f3b658c0f32785d4480e4840180edf1df4b658c01ca732d6480e4840
  bbox:
  - -98.8587356
  - 48.111412
  - -98.8583694
  - 48.1116076
publishable: true
---

# 78001993 — US Post Office and Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

US Post Office and Courthouse 1910 Greek Revival Ionic, 3.5-story steel frame granite/limestone, 84x68ft rectangular, pavilion/stairway north principal facade, rear pavilion south, grey limestone, copper-sheathed hip roof, granite ashlar foundation water table, three horizontal zones, entablature balustrade parapet, 5 bays center 3 pavilion segmental-arch apertures granite stairs light posts. Section 7 read; Photos PDF fetched.

Chosen GERS `14db5235-4972-422c-ae37-95926835b414` v2, score 90.0, dist 0.0m,
area 525.8m2, sources ['OpenStreetMap', 'Microsoft ML Buildings']. Identity: certain: point-in named Lake Region Heritage Center footprint score 90; 84x68ft matches 526m2.
Status: finished pending judge. Held: None.
Anchor = footprint ring vertex-mean (-98.858559775, 48.11153365625), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 12.5m, total 15.5m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5 fix (2026-12-30)

Independent judge HELD stage 3: Entablature/balustrade, segmental-arch pavilion bays and granite stairs weak; one elevation near-blank, copper hip roof over-dominant. Stage-5 fix: limestone via baseColorFactor, balustrade parapet on all sides, segmental-arch pavilion bays, rear elevation windows, horizontal zone bands and broad granite stair. Regression check: existing massing/openings retained except where noted above; window rhythm and silhouette re-checked against nomination evidence. `rounds/stage-5.gltf` is hash-identical to the no-argument `candidate.gltf`. Verdict/scores unchanged pending re-judge.
