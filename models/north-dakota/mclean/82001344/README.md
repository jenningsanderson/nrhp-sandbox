---
nrhp_ref: '82001344'
name: Holy Trinity Ukrainian Greek Orthodox Church
state: north-dakota
county: McLean
city: Wilton
address: Bismarck Ave. and 6th St.
gers_id: 36e2fc70-112f-431f-9ba4-89ee1276073b
status: finished
held_reason: null
lon: -100.7904585
lat: 47.159680949999995
eave_height_m: 4.6
total_height_m: 11.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001344.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001344.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001344
quality:
  verdict: PASS
  score: 3.7
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: 019ff8ce-3d9d-4e54-a35c-0588cc34e9ad
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 4
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -100.7904585
  lat: 47.159680949999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000031f54e60953259c0af8339306f94474031f54e60953259c0a28790a971944740ff36305e983259c0a28790a971944740ff36305e983259c0af8339306f94474031f54e60953259c0af8339306f944740
  bbox:
  - -100.7905498
  - 47.1596432
  - -100.7903672
  - 47.1597187
publishable: true
---

# 82001344 — Holy Trinity Ukrainian Greek Orthodox Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate, hash-identical to candidate). No stage-4: the separate judge gate
scores stage 3 unchanged. Sculptor pass only — no self-judging; quality
scores/verdict pending judge. Rendered with `pipeline/render_gltf_png.py`
and compared with nomination photos where digitized.

## Evidence + match decision

Small wood-frame church: five-sided apse east, square nave, square bell tower/vestibule center west front, narrow clapboards, concrete foundation, trio of mitered-arch windows N/S nave, louvered tower, truncated pyramid roofs nave+tower, apsidal hip, three green/gold lukovitsa onion domes on octagonal drums with Greek crosses, brick chimney NW nave. Photo viewed.

Chosen GERS `36e2fc70-112f-431f-9ba4-89ee1276073b` v1, score 63.0, dist 0.2m,
area 116.2m2, sources ['OpenStreetMap']. Identity: certain: score 63, name-sim 0.93 Holy Trinity Ukrainian Orthodox Church, dist 0.2m.
Status: finished pending judge.
Anchor = footprint ring vertex-mean (-100.7904585, 47.159680949999995), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.6m, total 11.5m.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
