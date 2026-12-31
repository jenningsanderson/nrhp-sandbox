---
nrhp_ref: '94000380'
name: Morency Paint Shop and Apartment Building
state: vermont
county: Caledonia
city: St. Johnsbury
address: 73--77 Portland St.
gers_id: acf8318f-07e4-48f4-b304-cd5f86588604
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Two-story Queen
  Anne front porch with turned posts/rails/brackets and polygonal bay with faceted hip fix the stage-3
  discrepancy, with rear ell/garage articulation added; still held because rear wing/ells/garage remain
  undifferentiated gable/flat masses in the merged footprint and side/rear windows are sparse against
  the photo's regular bay rhythm.
lon: -72.00790912
lat: 44.42038273
eave_height_m: 7.6
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000380.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000380.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000380
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Two-story Queen
    Anne front porch with turned posts/rails/brackets and polygonal bay with faceted hip fix the stage-3
    discrepancy, with rear ell/garage articulation added; still held because rear wing/ells/garage remain
    undifferentiated gable/flat masses in the merged footprint and side/rear windows are sparse against
    the photo's regular bay rhythm.
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.5
  - 3.5
  - 3.0
footprint_problem: complex merged footprint; rear ells simplified to masses
sculpt: sculpt.py
anchor:
  lon: -72.00790912
  lat: 44.42038273
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b000000ff6cf5e6810052c0511cf631d53546406fee5465840052c0db19a6b6d435464034075273830052c04593d5beca354640ca141857810052c05d5fda26cb3546406a0cdf67810052c00947dad7cb3546400c2483377f0052c009d11044cc354640483c34877f0052c096ad9a8ccf3546404ddc2a88810052c0669fc728cf354640f3efe9a0810052c0a19dd32cd035464047a9296e810052c09b98e436d0354640ff6cf5e6810052c0511cf631d5354640
  bbox:
  - -72.0080808
  - 44.4202498
  - -72.0077647
  - 44.4205687
publishable: false
---

# 94000380 — Morency Paint Shop and Apartment Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 2.5-story gable-front Queen Anne building (1890), 8 apartments, clapboards, asphalt roof, concrete-covered brick foundation, gable wall dormer east slope, two interior ridge chimneys (Section 7).
- 2-story Queen Anne front porch (turned posts/balusters, differing levels), 2-story polygonal bay in second front bay; 2-story rear wing, 2-3-story flat-roof rear ell (former barn), c.1924 garage ell.
- Footprint merges main block + rear wing/ells (509m2); all masses modelled.

## Match decision

confident (point-in-footprint, score 90). Chosen acf8318f-07e4-48f4-b304-cd5f86588604 score 90.0, dist 0.0m,
area 509.2m2, Overture height 10.8, name None,
evidence ['point-in-footprint', 'dist 0.0m']. Anchor = footprint ring vertex-mean
(-72.00790912, 44.42038273), never the NRHP point [-72.00791728199994, 44.42041628800007].
Footprint problem: complex merged footprint; rear ells simplified to masses.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.6m/ridge 10.8m main block; Overture height 10.8m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.7 (massing/roof 3.0,
openings/bays 2.5, features 2.0, materials/color
3.0, footprint fit 3.0). Largest discrepancy:
2-story Queen Anne front porch and polygonal bay do not read; rear wing/ells/garage simplified to undifferentiated gable/hip masses with sparse windows. Identity: confident (point-in-footprint, score 90). Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `uv run python sculpt.py` exit 0): Two-story Queen Anne front porch given decks, entablatures, five turned posts per level, baluster rails, brackets and hip roof; bay rebuilt polygonal with canted-face windows and faceted hip; rear ell parapet cornice, rear-wing entablature, garage-ell door and foundation band added to articulate the merged masses.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
