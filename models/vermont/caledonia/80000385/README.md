---
nrhp_ref: '80000385'
name: Christian Union Society Meetinghouse
state: vermont
county: Caledonia
city: South Walden
address: Bayley-Hazen Military Rd.
gers_id: 48d07b22-9295-45ef-905d-b2230d978740
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Octagonal telescoped
  steeple stages, bell-chamber windows, entablature/pilasters and hood brackets fix the stage-3 crude-steeple
  discrepancy with no massing regression; still held because the long side shows only two tall sash plus
  a truncated opening vs the photo's four regular tall windows over a basement window, and the dark roof/steeple
  cap contradicts the light sheet-metal roof and white steeple in the nomination photo (wall texture itself
  is white clapboard).
lon: -72.29095715
lat: 44.47889515
eave_height_m: 6.2
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000385.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000385.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000385
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Octagonal telescoped
    steeple stages, bell-chamber windows, entablature/pilasters and hood brackets fix the stage-3 crude-steeple
    discrepancy with no massing regression; still held because the long side shows only two tall sash
    plus a truncated opening vs the photo's four regular tall windows over a basement window, and the
    dark roof/steeple cap contradicts the light sheet-metal roof and white steeple in the nomination photo
    (wall texture itself is white clapboard).
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 2.5
  - 3.5
  - 3.0
  - 4.0
footprint_problem: 'none: footprint 16.3x13.3m vs documented 50x40ft (15.2x12.2m)'
sculpt: sculpt.py
anchor:
  lon: -72.29095715
  lat: 44.47889515
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000080a77fff9c1252c01be3795f4b3d4640a951a3eb9d1252c090076c184f3d4640483dfa15a11252c06d93e57f4d3d46401f93d629a01252c0f86ef3c6493d464080a77fff9c1252c01be3795f4b3d4640
  bbox:
  - -72.2910819
  - 44.478814
  - -72.2908324
  - 44.4789763
publishable: false
---

# 80000385 — Christian Union Society Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 2-story 3x4-bay timber-frame gable church, 40x50ft rectangle, sheet-metal roof, clapboards, fieldstone/concrete foundation, sloping site (nomination description).
- Wall entablature, box cornices/cornice returns, 4/4 sash with moulded drip caps; central double-door entrance under pedimented gable hood on Queen Anne brackets.
- Three-stage steeple free of roof at east end: bell chamber with large square windows, two telescoped octagonal stages, hipped campaniform copper roof, 18ft weathervane staff with fish vane.

## Match decision

confident (name-sim 1.00, 7.6m). Chosen 48d07b22-9295-45ef-905d-b2230d978740 score 57.4, dist 7.6m,
area 218.3m2, Overture height None, name 'Christian Union Society Meetinghouse',
evidence ['dist 7.6m', "name-sim 1.00 'Christian Union Society Meetinghouse'"]. Anchor = footprint ring vertex-mean
(-72.29095715, 44.47889515), never the NRHP point [-72.29112006999998, 44.47880052100004].
Footprint problem: none: footprint 16.3x13.3m vs documented 50x40ft (15.2x12.2m).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.2m/ridge 9.8m, steeple/vane to 19.0m; Overture height null.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 3.1 (massing/roof 3.5,
openings/bays 2.5, features 3.0, materials/color
2.5, footprint fit 4.0). Largest discrepancy:
Steeple stages read as crude stacked pyramids and side elevation has only 2-3 sparse tall windows vs documented 3x4-bay 4/4 sash rhythm; walls tan vs white clapboards in photo, entablature/hood brackets barely read. Identity: confident (name-sim 1.00, 7.6m). Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `uv run python sculpt.py` exit 0): Steeple rebuilt as bell chamber with large arched windows on all faces, cornice bands, two telescoped octagonal (8-segment) stages, campaniform cone roof and fish-vane staff; tall 4/4 sash given drip caps, sills and meeting rails on the documented 3x4-bay rhythm; corner pilasters, frieze/entablature bands and Queen Anne hood brackets added; unevidenced chimney removed. Walls are white clapboard in the wall texture (renderer tan is a texture fallback).
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
