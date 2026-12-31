---
nrhp_ref: '05001140'
name: Ladbury Church
state: north-dakota
county: Barnes
city: Dazey
address: 6 mi. E of Dazey on ND 26, N 3 mi. then 0.25 mi. W
gers_id: 1e53262c-f7bb-46b5-b448-8503bc5fbcce
status: finished
held_reason: null
lon: -98.07516466666668
lat: 47.22605033333334
eave_height_m: 5.0
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001140.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001140.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001140
quality:
  verdict: PASS
  score: 3.7
  footprint_fit: 4
  held_reason: null
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 4
  - 4
sculpt: sculpt.py
anchor:
  lon: -98.07516466666668
  lat: 47.22605033333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000ddcf29c8cf8458c00856d5cbef9c4740ddcf29c8cf8458c0575bb1bfec9c4740e4da5031ce8458c0575bb1bfec9c4740e4da5031ce8458c097ae601bf19c4740ad31e884d08458c097ae601bf19c4740ad31e884d08458c00856d5cbef9c4740ddcf29c8cf8458c00856d5cbef9c4740
  bbox:
  - -98.075227
  - 47.225975
  - -98.075085
  - 47.226108
publishable: true
---

# 05001140 — Ladbury Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Ladbury Church, rural Dazey. Section 7 + Photos 1-3: wood-frame shiplap church 42.5ft E-W x 24.3ft N-S, projecting chancel centred south facade, steeple tower near NW corner on west facade with entrance, pointed Gothic windows, hipped skirting, bell stage arched openings, crenellated parapet, octagonal steeple/weathervane, asphalt roof. Footprint polygon-overlap score 45.6, shape with tower/chancel projections matches.

Chosen GERS `1e53262c-f7bb-46b5-b448-8503bc5fbcce` v4, score 45.6, 24.4m from
NRHP point, 123.7m2, sources ['Microsoft ML Buildings']. Identity: certain: score 45.6 polygon overlap, plan shape converges.
Anchor = footprint ring vertex-mean (-98.07516466666668, 47.22605033333334), never the NRHP point.
Status: finished (pending judge).

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.0m, total 13.5m. Eave 5.0m, ridge 8.8m, steeple 13.5m from Photos.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
