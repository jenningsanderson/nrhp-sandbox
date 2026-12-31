---
nrhp_ref: '85002979'
name: Burke County Courthouse
state: north-dakota
county: Burke
city: Bowbells
address: Main St.
gers_id: edfab2be-64b6-4f9e-9345-c9194479face
status: finished
held_reason: null
lon: -102.2487416
lat: 48.800852963636366
eave_height_m: 10.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002979.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002979.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002979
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
  - 4
  - 4
  - 3.5
  - 3
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -102.2487416
  lat: 48.800852963636366
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000d06c0d5be98f59c0a49fba0386664840b164332ceb8f59c069d5f89683664840882aa160eb8f59c01633c2db83664840db9b29beeb8f59c0c23467d883664840588c5f1dec8f59c06374e55883664840d47c957cec8f59c099733ada82664840349cd77dec8f59c02371ea5e826648405dd66949ec8f59c00bd3f71a826648401b82e332ee8f59c024d97e8d7f66484058a60469eb8f59c08b68e0ec7b664840d7f09991e68f59c00b2f1c6382664840d06c0d5be98f59c0a49fba0386664840
  bbox:
  - -102.2489135
  - 48.8006569
  - -102.2484478
  - 48.8009648
publishable: true
---

# 85002979 — Burke County Courthouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

Burke County Courthouse (1928, Toltz King Day), Main St, Bowbells. Section 7 +
Photo from NW viewed: Federalist/Adamesque brick, flat inconspicuous roof,
projecting entry bay with segmental arched door hood, sandstone sills, recessed
header brick scoring at entry/base/corners every sixth course, original 6/6 and
9/9 double-hung windows, decorative stone at cornice, main-floor lintel level
and base dividing facade in three, 1979 rear addition (SE, low, modelled plain),
aluminium front doors. Photo: centre bay tall window over entry, three bays
each side, stone banding.

Chosen GERS `edfab2be-64b6-4f9e-9345-c9194479face` v1, score 90.0, 0.0m from
NRHP point, 557.6m2, sources ['OpenStreetMap']. Identity: certain: point-in-footprint; rotated plan 31x17.5m + NW entry bay matches photo from NW, Main St front NW.
Anchor = footprint ring vertex-mean (-102.2487416, 48.800852963636366), never the NRHP point.
Status: finished pending judge.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 10.4m, total 11.0m. Three levels (raised basement+2) eave 10.4m/parapet 11.0m from photo; Overture height absent. Frame u NE, v NW, front +v.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
