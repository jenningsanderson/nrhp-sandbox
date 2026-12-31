---
nrhp_ref: '86001035'
name: Cornwall Town Hall
state: vermont
county: Addison
city: Cornwall
address: VT 30
gers_id: a84646ba-ba5d-42da-9693-651b1cf85320
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Walled/fenestrated
  rear shed addition, Italianate pierced ornament and eave brackets, peaked lintels/shutters and widened
  frontispiece fix the stage-3 flat-slab/absent-ornament discrepancy; still held because identity is reassigned
  by name 184.1m from the point, ornament reads tiny/garbled, and the rear addition is crude.
lon: -73.209330725
lat: 43.96131915
eave_height_m: 6.8
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001035.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001035.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001035
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Walled/fenestrated
    rear shed addition, Italianate pierced ornament and eave brackets, peaked lintels/shutters and widened
    frontispiece fix the stage-3 flat-slab/absent-ornament discrepancy; still held because identity is
    reassigned by name 184.1m from the point, ornament reads tiny/garbled, and the rear addition is crude.
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 2.5
footprint_problem: weak match reassessed by name
sculpt: sculpt.py
anchor:
  lon: -73.209330725
  lat: 43.96131915
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006872d64c634d52c01711c5e40dfb4540ddaa35de674d52c0880e266a0efb4540d7d3580c684d52c012746a1d0bfb45402cfb647b634d52c0cbf5b6990afb45406872d64c634d52c01711c5e40dfb4540
  bbox:
  - -73.2094756
  - 43.961261
  - -73.2091858
  - 43.9613774
publishable: false
---

# 86001035 — Cornwall Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Cornwall Town Hall 1880: 2.5-story 3x4-bay Italianate clapboard gable-front, slate roof, twin ridge chimneys, full entablature with returns, pierced ornament, 2/2 sash peaked lintels/shutters (Sec.7 via county survey).
- c.1905 rear 1-story shed addition.

## Match decision

reassigned: named Cornwall Town Hall footprint a84646ba from neighbouring record candidates; top candidate was church/other. Chosen a84646ba-ba5d-42da-9693-651b1cf85320 score 15.0, dist 184.1m,
area 251.6m2, Overture height 12.9, name 'Cornwall Town Hall',
evidence ["name-sim 0.60 'Cornwall Town Hall'"]. Anchor = footprint ring vertex-mean
(-73.209330725, 43.96131915), never the NRHP point [-73.21404357899996, 43.961511966000046].
Footprint problem: weak match reassessed by name.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.8m/ridge 10.0m from 2.5 stories.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.90/5** (massing_roof 3.0,
openings_bays 3.0, features 2.5, materials_color 3.5,
footprint_fit 2.5). Identity: reassigned by name (score 15.0, dist 184.1m, named Cornwall Town Hall).
Largest discrepancy: Named identity is 184.1m from the NRHP point; rear shed addition is a flat slab, Italianate pierced ornament, peaked lintels and shutters are absent, and 3x4-bay frontispiece/entablature returns are plain bands despite twin chimneys reading.

Stage-5 changes, addressing that discrepancy first: Rear shed addition walled and fenestrated instead of a flat slab; Italianate pierced ornament row and eave brackets added; peaked lintels and shutters on the 3x4-bay front, widened frontispiece pilasters with entablature return. Identity reassigned by name at 184.1 m as flagged.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
