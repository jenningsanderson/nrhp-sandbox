---
nrhp_ref: '88000986'
name: State Bank of Antler
state: north-dakota
county: Bottineau
city: Antler
address: Antler Sq.
gers_id: 7a123800-1622-4040-9973-acb804abd8f9
status: finished
held_reason: null
lon: -101.28261474
lat: 48.970879659999994
eave_height_m: 7.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000986.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000986.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000986
quality:
  verdict: PASS
  score: 3.7
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: e410dd0f-afdc-4f06-8dfc-163ca03f4625
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.5
sculpt: sculpt.py
anchor:
  lon: -101.28261474
  lat: 48.970879659999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000025a6553e155259c011a38c5d477c48401d39d219185259c0f32dbd47477c4840b2e19f08185259c0e91be269437c484084ae8e2d155259c00791b17f437c484025a6553e155259c011a38c5d477c4840
  bbox:
  - -101.282721
  - 48.9708073
  - -101.2825426
  - 48.9709279
publishable: true
---

# 88000986 — State Bank of Antler

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (footprint lock + massing), `stage-2.gltf`
(identity: openings/features), `stage-3.gltf` (materials + refinement
candidate). No stage-4: the separate judge gate scores stage 3 unchanged.
Sculptor pass only — no self-judging; quality scores/verdict pending judge.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination
photos where digitized.

## Evidence + match decision

State Bank of Antler (1905), Antler Sq. Section 7 read (Photos not digitized): 2-story wood-frame Neo-Classical Revival clad pressed metal simulating cut stone, square plan 40ft/side, each elevation 5 bays by giant pilasters + semicircular arches, low-pitched hipped roof behind parapet divided by pedestals 5 bays/side, main entry central bay south, large fixed sash other south bays, 2/2 sash 2nd floor, 2-car garage addition east side, concrete foundation.
Match: certain: point-in-footprint, Overture name State Bank of Antler; duplicate refs 88000986 + 100003620 grouped on one GERS/model.
Chosen GERS `7a123800-1622-4040-9973-acb804abd8f9` v2, score 115.0, 0.0m from
NRHP point, 167.6m2, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Anchor = footprint ring vertex-mean (-101.28261474, 48.970879659999994), never the NRHP point.

## Model / stages / palette / heights

1. Massing: footprint-rooted primary volumes and roof forms per evidence.
2. Identity: openings, bays, doors and identity features per Section 7/photos.
3. Materials/finish: palette/texture, cornices, signs, steps, chimneys and
   small features; candidate for judge.

Heights: eave 7.4m, total 8.6m. Eave 7.4m/parapet 8.6m from 2-story form; Overture height 5.64m mean.
Gaps/inference are stated in the sculpt.py docstring and match flag above;
unseen elevations follow the documented rhythm. Lettering/sign text is
represented by sign boards only, not modelled as text.

## Stage-5 fix round (2026-12-30)

Five-bay giant-pilaster rhythm completed on all elevations with parapet pedestals on every side; semicircular arches narrowed; pressed-metal simulated-stone coursing bands, concrete foundation and lower windows on N/W added; stone-grey wall/dark glazing explicit; centred on footprint extent. Fix folded into clean no-arg `sculpt.py` (large planes panelized and documented wall colour set as baseColorFactor over near-white texture so renders show it, not renderer tan; dark glazing); `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `~/.local/bin/uv run python sculpt.py` exit 0 and rendered vs nomination photos/text and stage-3 from both viewpoints (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
