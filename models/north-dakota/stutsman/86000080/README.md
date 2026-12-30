---
nrhp_ref: '86000080'
name: Seiler Building
state: north-dakota
county: Stutsman
city: Jamestown
address: 110 First St. E
gers_id: 5510cad3-5b3f-46dc-8dc3-cb962c3ec55c
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Merged footprint
  with Memorial Building east unchanged; long block reads against the compact pedimented front and SEILER
  tablet is a lettering field only.
lon: -98.70727285000001
lat: 46.9084804
eave_height_m: 5.6
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000080.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000080.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000080
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Merged footprint
    with Memorial Building east unchanged; long block reads against the compact pedimented front and SEILER
    tablet is a lettering field only.
  sculptor_agent: b954a58f-4118-468b-aead-ff0f6c3074d4
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3.5
  - 3.5
  - 3.5
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -98.70727285000001
  lat: 46.9084804
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d600a5a146ad58c04a05ba9b4c744740f430598146ad58c0121f8e6445744740cd0b0b4941ad58c04e092d9045744740afdb566941ad58c085ef58c74c744740d600a5a146ad58c04a05ba9b4c744740
  bbox:
  - -98.707436
  - 46.9083677
  - -98.7071097
  - 46.9085931
publishable: false
---

# 86000080 — Seiler Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized. Text + Photos PDFs digitized in NPS cache, read/viewed.

## Evidence + match decision

Seiler Building (1904), 110 First St E, Jamestown. Section 7 + Photos 1-3: rectangular one-story brick, flat roof, rusticated granite foundation/full basement, north front facade with arched doorway (brick pilasters, limestone capitals/keystone) beside large display window with entablature, brick entablature with dentils/frieze/wood cornice on front+west, brick pediment with limestone SEILER tablet and curved limestone coping, wide limestone stair, rear four arched openings, west five rounded-arch windows. Footprint square merged with Memorial Building attached east (1960s); Seiler modelled as west portion, front north.

Chosen GERS `5510cad3-5b3f-46dc-8dc3-cb962c3ec55c` v1, score 33.8, 6.2m from
NRHP point, 594.1m2, sources ['OpenStreetMap']. Identity: assumptive nearest 6.2m (score 33.8<34); footprint merged east with Memorial Building.
Anchor = footprint ring vertex-mean (-98.70727285000001, 46.9084804), never the NRHP point.
Status: held — assumptive nearest <=25m (6.2m, score 33.8<34) + merged east footprint; west portion modelled.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 5.6m, total 7.2m. Eave 5.6m raised first floor over basement, pediment 7.2m from Photos.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage 5

Stage-5 fix (2026-12-30, tranche I HELD; candidate = `rounds/stage-5.gltf`): brick pediment enlarged in stepped tiers with curved-coping read, limestone SEILER tablet enlarged with inset lettering field, dentilled entablature/bracket rows completed on front and west, arched doorway pilasters/capitals/keystone and display-window entablature strengthened, granite foundation band added, east arched openings filled. Merged-east footprint trap unchanged (west portion modelled); arched rhythm kept. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination evidence in nps-cache and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict/scores unchanged pending independent re-judge; judge scores in JUDGE.md are the stage-3 gate.
