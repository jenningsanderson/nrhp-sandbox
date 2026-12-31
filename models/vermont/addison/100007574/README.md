---
nrhp_ref: '100007574'
name: Addison Town Hall
state: vermont
county: Addison
city: Addison
address: 4970 VT 22A
gers_id: 8534a6c1-913f-4a3b-a8c9-fc4b529f0f73
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; MPS-substitute
  evidence only: keystoned arched windows, wall pilasters and entablature/bracket band now read in regular
  rhythm. Remaining: nomination not digitized, form inferred from MPS type, and the shrunk cupola remains
  unverified; peaked lintelboards/modillions are faint and windows are solid blue slabs.'
lon: -73.30279469999999
lat: 44.08887015
eave_height_m: 7.0
total_height_m: 11.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007574.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007574.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007574
  substitute: Historic Government Buildings MPS + Town of Addison history (NPS not digitized)
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; MPS-substitute
    evidence only: keystoned arched windows, wall pilasters and entablature/bracket band now read in regular
    rhythm. Remaining: nomination not digitized, form inferred from MPS type, and the shrunk cupola remains
    unverified; peaked lintelboards/modillions are faint and windows are solid blue slabs.'
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge (judge-addison-a.json)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 3.5
footprint_problem: none for footprint; nomination not digitized, form from MPS substitute
sculpt: sculpt.py
anchor:
  lon: -73.30279469999999
  lat: 44.08887015
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000040bd19355f5352c0b010678f610b4640c8abbd99625352c0a462adeb610b46403936f1c4625352c082c64ca25e0b4640b1474d605f5352c08e7406465e0b464040bd19355f5352c0b010678f610b4640
  bbox:
  - -73.3029034
  - 44.0888145
  - -73.302686
  - 44.0889258
publishable: false
---

# 100007574 — Addison Town Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 judge HELD; stage-5 fix applied, pending independent re-judge; no new score claimed.**

Materials gap/substitute: Historic Government Buildings MPS + Town of Addison history (NPS not digitized)

## Evidence (Section 7 / nomination materials)

- 1872 Addison Town Hall and School, 2-story town meeting hall/school grades 1-9 next to Baptist Church at Routes 17/22A (substitute).
- Historic Government Buildings MPS: peaked lintelboards, wooden cornice brackets, wall pilasters, entablature with modillion/dentils, keystoned arched windows.
- Footprint 16.6x11.2m named Addison Town Hall; clapboard gable form inferred from MPS type and footprint, flagged.

## Match decision

confident (point-in-footprint, named Addison Town Hall, score 115). Chosen 8534a6c1-913f-4a3b-a8c9-fc4b529f0f73 score 115.0, dist 0.0m,
area 185.8m2, Overture height 14.7, name 'Addison Town Hall',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Addison Town Hall'"]. Anchor = footprint ring vertex-mean
(-73.30279469999999, 44.08887015), never the NRHP point [-73.30285822999997, 44.088900015000036].
Footprint problem: none for footprint; nomination not digitized, form from MPS substitute.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/ridge 10.2m/cupola 12.6m from 2 stories; Overture height 14.7m ML over-read.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.50/5** (massing_roof 2.5,
openings_bays 2, features 2, materials_color 2.5,
footprint_fit 3.5). Largest discrepancy: Nomination not digitized, MPS substitute/inferred form: peaked lintelboards, cornice brackets, wall pilasters and modillioned entablature are absent, keystoned arched windows become irregular pointed slits, and the small roof cupola is unverified against the substitute evidence.

Stage-5 changes, addressing that discrepancy first: MPS-substitute evidence flagged. Keystoned arched windows widened; wall pilasters, peaked lintelboards, denser cornice brackets/modillions and deep entablature added per MPS description; unverified cupola shrunk (retained, flagged) rather than enlarged.
Common fixes where applicable: regularised/widened sash with lighter glass
accent (not black/green slabs), foundation bands in light stone trim,
brick/stone chimneys in wall material and narrower/seated (not oversize
black stacks). Identity/footprint flags from the judge are retained
unchanged: confident (point-in-footprint, named Addison Town Hall, score 115); footprint problem: none for footprint; nomination not digitized, form from MPS substitute.

Regression/detail pass vs stage 3: existing massing, footprint rooting and
regular bay rhythm retained unless explicitly corrected above; no
unevidenced complexity added beyond the nomination evidence / judge
discrepancy. `sculpt.py` is a clean standalone final model (single
`build()`, no stage parameter); `candidate.gltf` verified identical to
`rounds/stage-5.gltf` (md5 d18bbe43f88226804f2c67ee6f1703df) by a no-arg `python3 sculpt.py` run.
**Verdict pending independent re-judge; stage-3 scores above kept, no new
score claimed, status unchanged (held).**
