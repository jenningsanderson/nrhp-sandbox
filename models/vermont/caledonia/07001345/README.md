---
nrhp_ref: '07001345'
name: Union Meeting House
state: vermont
county: Caledonia
city: Burke
address: 2614 Burke Hollow Rd.
gers_id: 959bf10f-50f9-4346-a2b3-25d73de2e4a1
status: finished
held_reason: null
lon: -71.94818605
lat: 44.62205985
eave_height_m: 5.6
total_height_m: 16.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001345.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001345.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001345
quality:
  verdict: PASS
  score: 3.6
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 4.0
footprint_problem: 'none: rectangular footprint 17.0x13.4m vs documented 55x40ft (16.8x12.2m), modelled
  to footprint'
sculpt: sculpt.py
anchor:
  lon: -71.94818605
  lat: 44.62205985
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000d9e53daacfc51c037a79201a04f4640eec38bcfaefc51c0363ffed2a24f4640f304c24eb1fc51c06140e54e9f4f464011df8959affc51c063a8797d9c4f46400d9e53daacfc51c037a79201a04f4640
  bbox:
  - -71.948322
  - 44.6219632
  - -71.9480501
  - 44.6221565
publishable: true
---

# 07001345 — Union Meeting House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1.5-story 3x5-bay Federal meeting house (1825-26), 40x55ft rectangular plan, front gable roof, white clapboards, green asphalt shingles, granite foundation (Section 7).
- Front: matching 6-panel doors, centred Palladian window with fanlight, matching fanlights over doors, raised wood deck; sides five tall 20/20 windows, rear three + round gable window, brick chimney.
- 1859 three-stage bell tower straddling front ridge: square base, louvered bell chamber with Doric corner columns, eight-sided spire and weathervane.

## Match decision

confident (name-sim 1.00, 14.9m). Chosen 959bf10f-50f9-4346-a2b3-25d73de2e4a1 score 50.1, dist 14.9m,
area 228.8m2, Overture height 9.7, name 'Union Meeting House',
evidence ['dist 14.9m', "name-sim 1.00 'Union Meeting House'"]. Anchor = footprint ring vertex-mean
(-71.94818605, 44.62205985), never the NRHP point [-71.94813803299996, 44.62228821300005].
Footprint problem: none: rectangular footprint 17.0x13.4m vs documented 55x40ft (16.8x12.2m), modelled to footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.6m/ridge 9.2m, spire to 16.5m from photos; Overture height 9.7m is ridge-scale.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
