---
nrhp_ref: '75000138'
name: Whitehill House
state: vermont
county: Caledonia
city: Ryegate
address: N of Ryegate on Groton-Peacham Rd.
gers_id: b3b7de2b-c4bb-4fd4-810f-084e38cda633
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Stage-5 fix partly
  lands: four-bay house front with centre door, two-bay gable ends, barn doors/hay-loft replacing uniform
  windows, ell door+two windows, connecting links, barn chimney removed. Remaining: house/barn/ell still
  sprawl diagonally with simplified junctions and relative scale unlike photos 1-2, barn doors token X
  panels, house front fenestration sparse, dormers generic.'
lon: -72.17396363
lat: 44.265501115
eave_height_m: 4.4
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000138.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000138.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000138
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Stage-5 fix partly
    lands: four-bay house front with centre door, two-bay gable ends, barn doors/hay-loft replacing uniform
    windows, ell door+two windows, connecting links, barn chimney removed. Remaining: house/barn/ell still
    sprawl diagonally with simplified junctions and relative scale unlike photos 1-2, barn doors token
    X panels, house front fenestration sparse, dormers generic.'
  sculptor_agent: e8acb5c6-29f0-45d5-be08-0c2d960e9688
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 3.0
  - 3.5
  - 3.0
footprint_problem: 'complex: footprint merges house, barn and ell; all modelled, junctions simplified'
sculpt: sculpt.py
anchor:
  lon: -72.17396363
  lat: 44.265501115
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000150000007037d263250b52c0c90567f0f72146402f06c545240b52c0abbea9fef7214640b2744f68230b52c03a799109f821464047342669230b52c0ce667a2ef8214640536c1679230b52c074435376fa2146409bc2ef4b220b52c056fc9584fa2146408369183e220b52c0ebbb6c85fa2146400d0e40b4200b52c0b532e197fa2146406c2d82b5200b52c05658baccfa214640ae0507c5200b52c01f813ffcfc214640e38e92b2200b52c0b44016fdfc2146406759411d200b52c0f0fca204fd21464055336b29200b52c0780888eefe214640a831c62c200b52c06583f178ff214640d8cc6b36200b52c06b82a8fb0022464030ca7dbc210b52c0ca8ae1ea0022464090d2b6ab210b52c049145ad6fd214640a6c695c4230b52c00725ccb4fd214640ee8c00b8230b52c07fbdc282fb214640f9ecca78250b52c00e4a9869fb2146407037d263250b52c0c90567f0f7214640
  bbox:
  - -72.1741621
  - 44.265379
  - -72.1738351
  - 44.265655
publishable: false
---

# 75000138 — Whitehill House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read and nomination photos viewed from
`cache-caledonia` (Text/Photos PDFs fetched sequentially from NPS).
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- 1.5-story house c.43x34ft, gable roof ridge parallel to front/rear, east gable end to Groton-Peacham Rd, front facing south, set back c.450ft (nomination description).
- Attached 1.5-story clapboard barn at southern end of west gable end and 1.5-story ell at NE corner, both sheet-metal gable roofs parallel to house ridge.
- Footprint merges house + barn + ell (359m2); all three masses modelled. Photos show house front and attached barn/ell.

## Match decision

assumptive-nearest (11.0m; only candidate, merged complex plan matches description). Chosen b3b7de2b-c4bb-4fd4-810f-084e38cda633 score 29.0, dist 11.0m,
area 359.3m2, Overture height 6.9, name None,
evidence ['dist 11.0m']. Anchor = footprint ring vertex-mean
(-72.17396363, 44.265501115), never the NRHP point [-72.17377723899995, 44.26538719400003].
Footprint problem: complex: footprint merges house, barn and ell; all modelled, junctions simplified.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.4m/ridge 7.4m (1.5 stories); Overture height 6.9m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Judge (stage 3) and stage-5 fix

Independent judge, stage 3: **HELD**, mean 2.8 (massing/roof 3.0,
openings/bays 2.5, features 2.5, materials/color
3.0, footprint fit 3.0). Largest discrepancy:
House/barn/ell masses sprawl diagonally with junctions simplified; house gable ends get five windows each and the front only three, against the photographed fenestration, barn and ell get uniform house windows with no large barn doors/openings, and dormers/chimneys are generic. All three merged-footprint masses are present but their relative scale/attachment does not match photos 1-2. Identity: assumptive-nearest (11.0m; only candidate, merged complex plan matches description). Full review in `JUDGE.md`.

Stage 5 (fix round, `rounds/stage-5.gltf` = `candidate.gltf`, rebuilt and
verified `python3 sculpt.py` exit 0): House depth corrected toward documented c.43x34ft and fenestration reversed to the photographs: four-bay front with centre door, two-bay gable ends with attic windows (was five windows on each gable end, three on the front); barn stripped of uniform house windows in favour of large barn doors on side and gable, hay-loft door and sparse small windows; ell given a door and two windows only; connecting links modelled between house-barn and house-ell so the merged masses attach; shed dormers on the house front; barn chimney removed; walls whitened with wall colour as baseColorFactor.
Regression check: stage-5 render compared with stage 3 — window/opening
rhythm kept regular and on the documented bays, no unevidenced complexity
added, silhouette details checked against Section 7/photos in
`cache-caledonia`. No self-score claimed; awaiting independent re-judge.
