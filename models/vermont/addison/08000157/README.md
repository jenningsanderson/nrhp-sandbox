---
nrhp_ref: 08000157
name: Bottum Farm
state: vermont
county: Addison
city: New Haven
address: 1423 North St.
gers_id: 2de08f99-17bf-4c9e-9658-b5cc6cbebc5c
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Both hipped entry
  porches are now open on columns and the 3x4-bay farmhouse rhythm, pilasters/cornice and exterior chimney
  read against photo 1. Remaining: attached wing/ell and six outbuildings remain omitted (photo 2 complex),
  moulded crowns/louvered shutters merge into green sash slabs, and exterior chimney is a tall cream shaft
  rather than brick.'
lon: -73.15833065000001
lat: 44.1445579
eave_height_m: 6.5
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000157.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000157.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000157
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Both hipped entry
    porches are now open on columns and the 3x4-bay farmhouse rhythm, pilasters/cornice and exterior chimney
    read against photo 1. Remaining: attached wing/ell and six outbuildings remain omitted (photo 2 complex),
    moulded crowns/louvered shutters merge into green sash slabs, and exterior chimney is a tall cream
    shaft rather than brick.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3
  - 3
  - 3
footprint_problem: 'complex farm: main farmhouse only; wing/ell/outbuildings separate footprints not modelled'
sculpt: sculpt.py
anchor:
  lon: -73.15833065000001
  lat: 44.1445579
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000adce20f4224a52c078955a947e12464037d208ec204a52c0cbefd9df7e1246408a2c8837214a52c06a4bc22a83124640e8e6d143234a52c016f142df82124640adce20f4224a52c078955a947e124640
  bbox:
  - -73.1584024
  - 44.1444879
  - -73.1582594
  - 44.1446279
publishable: false
---

# 08000157 — Bottum Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Bottum farmhouse: 2.5-story 3x4-bay gable-front Greek Revival, returns, corner pilasters, wide divided cornice, asphalt roof, mortared stone foundation, narrow clapboard (Sec.7).
- Central gable-end entrance and south entrance, both hipped entry porches; 6/6 sash with moulded crowns and louvered shutters; exterior brick chimney north eave wall.
- 1.5-story wing and ell attached west/north, plus six outbuildings (smithy, carriage/dairy barns, granary, garage, well house) are separate footprints, not modelled.

## Match decision

reassigned within NRHP polygon: chosen 2de08f99 14.6x10m h9.4 is farmhouse main block; larger 6ddc64b5 is dairy barn, smaller are outbuildings. Chosen 2de08f99-17bf-4c9e-9658-b5cc6cbebc5c score 30.0, dist 187.4m,
area 146.4m2, Overture height 9.4, name None,
evidence ['polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-73.15833065000001, 44.1445579), never the NRHP point [-73.15927081788357, 44.14618516244393].
Footprint problem: complex farm: main farmhouse only; wing/ell/outbuildings separate footprints not modelled.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.5m/ridge 9.6m from 2.5 stories; Overture height 9.4m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.60/5** (massing_roof 3,
openings_bays 2.5, features 2, materials_color 2.5,
footprint_fit 3). Largest discrepancy: Main farmhouse only; attached wing/ell and six outbuildings omitted. Hipped entry porches are tiny slabs, 6/6 sash lose moulded crowns/louvered shutters and turn irregular, corner pilasters/cornice returns are flat, and exterior brick chimney is a huge black stack.

Stage-5 changes, addressing that discrepancy first: Main farmhouse only (wing/outbuildings flagged). Both hipped entry porches rebuilt open on stouter columns (front+south); corner pilasters and wide divided cornice; moulded crowns over south sash, green shutter accent; exterior brick chimney grounded at north wall, narrower; stone foundation band.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: reassigned within NRHP polygon: chosen 2de08f99 14.6x10m h9.4 is farmhouse main block; larger 6ddc64b5 is dairy barn, smaller are outbuildings; footprint problem: complex farm: main farmhouse only; wing/ell/outbuildings separate footprints not modelled.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 4112eace76948ba7b0e0266aa7156f13) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
