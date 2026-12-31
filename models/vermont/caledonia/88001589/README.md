---
nrhp_ref: '88001589'
name: Lind Houses
state: vermont
county: Caledonia
city: South Ryegate
address: Pleasant St.
gers_id: 5f5a9f84-be39-46d1-9ef4-7ef9993595b7
status: held
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Queen Anne porch
  with hip roof, turned posts, brackets and rails plus the lowered rear shed wing fix the stage-3 porch/oversize-wing
  discrepancy with no regression to the 3x3-bay gable-front mass or white clapboard texture; still held
  because only one of the seven identical row houses is modelled (siblings are separate GERS footprints)
  and side elevations remain sparse/irregular.
lon: -72.13820211333334
lat: 44.185377446666664
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001589.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001589.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001589
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Queen Anne porch
    with hip roof, turned posts, brackets and rails plus the lowered rear shed wing fix the stage-3 porch/oversize-wing
    discrepancy with no regression to the 3x3-bay gable-front mass or white clapboard texture; still held
    because only one of the seven identical row houses is modelled (siblings are separate GERS footprints)
    and side elevations remain sparse/irregular.
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 3.5
footprint_problem: 'complex: seven-house row, only the matched unit modelled; siblings are separate GERS
  footprints'
sculpt: sculpt.py
anchor:
  lon: -72.13820211333334
  lat: 44.185377446666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000f70c3c52d80852c095c9bac9b91746405c316d49d80852c052448655bc174640912d2691d80852c07cc33357bc174640733ff1add90852c023c0e95dbc174640733ff1add90852c0a642e158bc174640fcf4e9c2d90852c0ef1af4a5b7174640fc28345ad80852c01f9f909db7174640dfca6d56d80852c0965929a9b81746406e122807d80852c09c5e189fb8174640f70fd88bd70852c09026288fb817464039ebf8d4d60852c0ddf18178b8174640b007ee9bd60852c00b22f719bc174640bb229d26d80852c05849754bbc1746406e403a2bd80852c0ed084c4cbc1746407a782a3bd80852c0888b9246bb174640f70c3c52d80852c095c9bac9b9174640
  bbox:
  - -72.1382911
  - 44.185291
  - -72.1380987
  - 44.185436
publishable: false
---

# 88001589 — Lind Houses

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Seven identical 2-story gable-front balloon-frame row houses c.1905, Colonial Revival/Queen Anne, each main block 24x32ft, 3x3 bays, brick foundation, clapboards, asphalt roof, interior brick chimney (Section 7).
- Each has 1-story Queen Anne front porch (turned posts, scrollsawn brackets, balustrade) and rear 1-story gable shed wing; #6/#7 rear carriage barns. Spaced c.10ft apart on Pleasant St.
- Chosen footprint is one row house (point-in-footprint); the other six are separate footprints and not modelled in this GERS model.

## Match decision

confident for one unit (point-in-footprint, score 90); row of seven not in single footprint. Chosen 5f5a9f84-be39-46d1-9ef4-7ef9993595b7 score 90.0, dist 0.0m,
area 203.4m2, Overture height 8.9, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.13820211333334, 44.185377446666664), never the NRHP point [-72.13819391699997, 44.18536690800005].
Footprint problem: complex: seven-house row, only the matched unit modelled; siblings are separate GERS footprints.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/ridge 9.4m (2.5-story main block); Overture height 8.9m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.9 (massing/roof 3.0,
openings/bays 3.0, features 2.5, materials/color
2.5, footprint fit 3.5). Largest discrepancy:
Only one of seven row houses modelled and its Queen Anne front porch does not read; rear 1-story shed wing is oversize full mass, walls tan vs white clapboards in photos. Identity: confident for one unit (point-in-footprint, score 90); row of seven not in single footprint. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `uv run python sculpt.py` exit 0): Queen Anne front porch given hip roof, entablature/frieze, six turned posts, scroll brackets and side rails; rear 1-story shed wing lowered (eave 3.6->2.9m, ridge 5.8->4.5m) so it no longer reads as a second full mass; brick foundation band and cornerboards added. Only the matched row-house unit is modelled; the other six are separate GERS footprints. Walls are white clapboard in the wall texture.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
