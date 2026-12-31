---
nrhp_ref: 05000188
name: Shedd, Josiah and Lydia, Farmstead
state: vermont
county: Caledonia
city: Peacham
address: 1721 Bayley-Hazen Rd.
gers_id: 0f1bd55e-f858-4fdb-9c4c-bc28527bf615
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Stage-5 fix lands:
  wing porch on granite slab with turned posts/balustrade/steps, pedimented doorway with sidelights, green
  shutters beside dark sash, wide shed wing dormer, varied wing fenestration. Remaining: doorway pediment/sidelights
  token at render scale, rear and wing-end walls near-blank, shutters only legible on main block, sash
  beige on wing. Bank barns/springhouse/corncrib separate footprints, not modelled.'
lon: -72.17666876285715
lat: 44.343727099999995
eave_height_m: 6.6
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000188.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000188.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000188
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Stage-5 fix lands:
    wing porch on granite slab with turned posts/balustrade/steps, pedimented doorway with sidelights,
    green shutters beside dark sash, wide shed wing dormer, varied wing fenestration. Remaining: doorway
    pediment/sidelights token at render scale, rear and wing-end walls near-blank, shutters only legible
    on main block, sash beige on wing. Bank barns/springhouse/corncrib separate footprints, not modelled.'
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 3.5
footprint_problem: 'complex farmstead: house+wing modelled; barns/springhouse/corncrib are separate footprints
  and not modelled'
sculpt: sculpt.py
anchor:
  lon: -72.17666876285715
  lat: 44.343727099999995
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000024000000bfcaebd2500b52c00168942efd2b46401e49ee55500b52c0079b9548fd2b464066f84f37500b52c019d8744efd2b46406c17e4784f0b52c06c04e275fd2b4640252367614f0b52c0e981ea7afd2b4640bae5d99b4e0b52c0d26d2ea3fd2b4640e44d7e8b4e0b52c0256c89a6fd2b4640277a2af14a0b52c01f4df564fe2b4640fd1186014b0b52c0d139e40bff2b46400f4f65074b0b52c042db2049ff2b4640b66224204b0b52c0951bfb48002c4640c89f03264b0b52c0477eb383002c4640c29a14304b0b52c0ca8ae1ea002c4640b0d062844b0b52c094d343d9002c4640b0fe74a84b0b52c05917b7d1002c464062026d614c0b52c02f6af7ab002c4640f1d35d7e4c0b52c01d2d18a6002c46401434773e4d0b52c0ca00ab7e002c464032a946544d0b52c04d83a279002c464079550cfc4d0b52c077d43d57002c4640737e2f2a4e0b52c01299034e002c46402b8716d94e0b52c0126bf129002c4640b45318004f0b52c041ef8d21002c4640ddb820b64f0b52c01842cefbff2b4640f52801d64f0b52c00605eff5ff2b46408fea2a93500b52c0b3d881ceff2b464036fee9ab500b52c0365b79c9ff2b46408f8b6a11510b52c0ada580b4ff2b464059ebd511510b52c0ada580b4ff2b46408f8b6a11510b52c0ee66fcb1ff2b464018135102510b52c036751e15ff2b4640d73accf2500b52c054049376fe2b4640ada415df500b52c0786ae4a9fd2b464012c946d6500b52c0ae974b4ffd2b46401eea2dd4500b52c0baa1293bfd2b4640bfcaebd2500b52c00168942efd2b4640
  bbox:
  - -72.1768231
  - 44.343664
  - -72.1764491
  - 44.343778
publishable: false
---

# 05000188 — Shedd, Josiah and Lydia, Farmstead

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 2.5-story Greek Revival Georgian-plan main block c.1838, 5x3 bays, c.38.5x28.5ft, with concurrent 1.5-story gable wing c.52ft long extending west, set back 4ft (Section 7).
- Weatherboard, asphalt-panel gable roofs, granite foundation, pedimented front doorway with full-length sidelights, 6/6 sash, two main-block chimneys plus large wing chimney.
- Wing porch c.27.5ft with granite slab floor and turned posts; dormer on wing roof. Farmstead also has two bank barns/springhouse/corncrib (separate footprints, not modelled).

## Match decision

reassigned-confident within NRHP polygon: chosen 0f1bd55e is 28.9x8.6m, matching documented main block + 52ft wing total length; the two squarer polygon footprints are the bank barns. Chosen 0f1bd55e-f858-4fdb-9c4c-bc28527bf615 score 30.0, dist 348.3m,
area 250.0m2, Overture height 10.0, name None,
evidence ['polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-72.17666876285715, 44.343727099999995), never the NRHP point [-72.1776581554232, 44.34681732198823].
Footprint problem: complex farmstead: house+wing modelled; barns/springhouse/corncrib are separate footprints and not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.6m/ridge 9.8m main block (2.5 stories); Overture height 10.0m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 3.1 (massing/roof 3.5,
openings/bays 3.0, features 2.5, materials/color
3.0, footprint fit 3.5). Largest discrepancy:
Wing porch is a thin floating slab on three columns with no granite floor, railing or turned posts; the pedimented front doorway with full-length sidelights is a plain door, shutters in the photos are absent (windows render solid dark red), the wing dormer is a small gabled box, and wing fenestration is a uniform six-window rhythm on both faces. Bank barns/springhouse/corncrib are separate footprints and not modelled. Identity: reassigned-confident within NRHP polygon: chosen 0f1bd55e is 28.9x8.6m, matching documented main block + 52ft wing total length; the two squarer polygon footprints are the bank barns. Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0): Wing porch rebuilt on a granite slab floor with turned posts (collars), entablature, shed roof, balustrade and steps; pedimented front doorway with fluted pilasters, triangular pediment, full-length sidelights and transom; green louvered shutters added beside the sash (accent changed from brick-red, which had made the windows render solid red; sash now dark); wing dormer rebuilt as a wide shed dormer; wing fenestration varied by face instead of a uniform six-window rhythm; centre ground window behind the door removed; chimneys dark masonry; walls whitened with wall colour as baseColorFactor.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
