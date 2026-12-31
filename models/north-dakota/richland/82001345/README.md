---
nrhp_ref: '82001345'
name: South Wild Rice Church
state: north-dakota
county: Richland
city: Galchutt
address: SE of Galchutt at US 81 and CR 8
gers_id: 2959f8ce-d1d1-411f-be1f-0f4838c38573
status: finished
held_reason: null
lon: -96.73640999999999
lat: 46.38369733333334
eave_height_m: 4.8
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001345.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001345.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001345
quality:
  verdict: PASS
  score: 3.8
  footprint_fit: 4
  held_reason: null
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4
  - 3.5
  - 3.5
  - 4
  - 4
sculpt: sculpt.py
anchor:
  lon: -96.73640999999999
  lat: 46.38369733333334
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000177fdb13242f58c0b56feeaf1e314740177fdb13242f58c0e65b1fd61b314740c6a69542202f58c0e65b1fd61b314740c6a69542202f58c05d8c81751c31474008b0c8af1f2f58c05d8c81751c31474008b0c8af1f2f58c0b56feeaf1e314740177fdb13242f58c0b56feeaf1e314740
  bbox:
  - -96.736577
  - 46.383662
  - -96.736309
  - 46.383749
publishable: true
---

# 82001345 — South Wild Rice Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

South Wild Rice Church (St. John's Lutheran), SE of Galchutt. Section 7 + Photos 1-3: single-story wood frame, 53ft long x 28ft wide, 11x12ft bell tower east facade, gable roof, fieldstone foundation, 4/4 roman-arch windows with paired blinds, paired roman-arch bell turret openings, pent roof/dentilled cornice, broached spire to 50ft weathervane, paired entry doors in tower. Footprint 20.6x9.6m incl. tower, score 36.3.

Chosen GERS `2959f8ce-d1d1-411f-be1f-0f4838c38573` v4, score 36.3, 3.7m from
NRHP point, 193.7m2, sources ['Microsoft ML Buildings']. Identity: certain: score 36.3, 3.7m, plan = 53x28ft + tower.
Anchor = footprint ring vertex-mean (-96.73640999999999, 46.38369733333334), never the NRHP point.
Status: finished (pending judge).

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 4.8m, total 15.2m. Eave 4.8m, ridge 8.4m, spire 15.2m = nomination 50ft to weathervane.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.
