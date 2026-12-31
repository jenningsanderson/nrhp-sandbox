---
nrhp_ref: '74000201'
name: Rokeby
state: vermont
county: Addison
city: Ferrisburg
address: N of Ferrisburg off U.S. 7
gers_id: fc24a634-8c45-4c6c-8f35-61f166644e53
status: held
held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Dormers, paired
  sash and wing/M-house separation improve stage 3. Remaining: central gable portico is barely readable
  (small slab, thin columns) vs the west-elevation photo, 1.5-story wing and 2-story M-house still merge
  confusingly, and icehouse/schoolhouse/outbuildings remain omitted from the complex.'
lon: -73.23749339999999
lat: 44.22259301666667
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000201.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000201.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000201
quality:
  verdict: HELD
  score: 2.9
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.9, verdict HELD); ships with quality noted; Dormers, paired
    sash and wing/M-house separation improve stage 3. Remaining: central gable portico is barely readable
    (small slab, thin columns) vs the west-elevation photo, 1.5-story wing and 2-story M-house still merge
    confusingly, and icehouse/schoolhouse/outbuildings remain omitted from the complex.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 2.5
  - 3.5
  - 2.5
footprint_problem: 'complex farm/museum: main house only, outbuildings separate'
sculpt: sculpt.py
anchor:
  lon: -73.23749339999999
  lat: 44.22259301666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d0000007b16dfab314f52c012b00c60801c46408cd42071344f52c06b2920ed7f1c464033a3c453344f52c01f64fe767e1c4640d352d4f4344f52c01931fd5c7e1c4640c1feebdc344f52c0ccc7ff2e7d1c4640aaedcb3e344f52c03d3b2a487d1c464015e9d907344f52c086973b8e7a1c4640e09398b1324f52c07abb6fc67a1c4640ce9bd4e1324f52c0ba8a20297d1c4640c99fb998304f52c06c1beb877d1c4640c3c8dcc6304f52c0fab5f5d37f1c464064bd079e314f52c08f47bab07f1c46407b16dfab314f52c012b00c60801c4640
  bbox:
  - -73.2376072
  - 44.2224901
  - -73.2373411
  - 44.2226677
publishable: false
---

# 74000201 — Rokeby

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Rokeby main residence: c.1790 1.5-story frame wing + 2-story clapboard M-house main portion, asphalt medium-pitch gable roofs, cut stone foundation (Sec.7).
- Single-story gable portico at central bay, paired 1900-addition sash, dormers on wing slopes, large chimney.
- Complex includes icehouse, schoolhouse and outbuildings as separate footprints, not modelled; chosen footprint is house complex.

## Match decision

reassigned within NRHP polygon: fc24a634 complex plan is main house+wing; rectangular 3b4de6ad is barn. Chosen fc24a634-8c45-4c6c-8f35-61f166644e53 score 30.0, dist 365.5m,
area 236.5m2, Overture height 8.7, name None,
evidence ['polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-73.23749339999999, 44.22259301666667), never the NRHP point [-73.2328968450385, 44.22339951298546].
Footprint problem: complex farm/museum: main house only, outbuildings separate.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.4m/ridge 9.4m from 2 stories; Overture height 8.7m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.40/5** (massing_roof 2.5,
openings_bays 2.5, features 2, materials_color 2.5,
footprint_fit 2.5). Largest discrepancy: Main house only, outbuildings omitted: 1.5-story wing and 2-story M-house merge confusingly, single-story gable portico at central bay is absent, paired sash/dormers are tiny/irregular, and cut-stone foundation is a dark band on beige clapboard.

Stage-5 changes, addressing that discrepancy first: Main house only (outbuildings flagged). Central gable portico opened on stouter columns with entablature; paired sash added on main front; dormers enlarged; wing vs 2-story M-house separated by cornice/foundation bands; cut-stone foundation band; brick chimneys smaller.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: reassigned within NRHP polygon: fc24a634 complex plan is main house+wing; rectangular 3b4de6ad is barn; footprint problem: complex farm/museum: main house only, outbuildings separate.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 5b3c497c2ac46ad18982ea177a5110d2) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
