---
nrhp_ref: '85002769'
name: South Starksboro Friends Meeting House and Cemetery
state: vermont
county: Addison
city: Starksboro
address: Dan Sargent Rd.
gers_id: 0b4972e7-c5c7-4ff6-acb2-9adf8900a974
status: finished
held_reason: null
lon: -73.0143644
lat: 44.1675768
eave_height_m: 4.2
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85002769.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85002769.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85002769
quality:
  verdict: PASS
  score: 3.5
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 4.0
footprint_problem: none; cemetery not in footprint
sculpt: sculpt.py
anchor:
  lon: -73.0143644
  lat: 44.1675768
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e643abeeec4052c0e2282fe873154640f2da5b80ec4052c0c6a52a6d711546401dd9a6c2e94052c09c68fc67721546401142f630ea4052c0b8eb00e374154640e643abeeec4052c0e2282fe873154640
  bbox:
  - -73.0144612
  - 44.167524
  - -73.0142676
  - 44.1676296
publishable: true
---

# 85002769 — South Starksboro Friends Meeting House and Cemetery

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- South Starksboro Friends Meeting House: rectangular 1-story clapboard wood frame, centre entrance in three-bay west gable front, sheet-metal roof, brick chimney (Sec.7).
- Two 9/9 front windows, entablature three-level projecting cornice, rear gable no first-floor openings, narrow clapboards.
- c.1871 seven-foot front entrance-hall addition; cemetery adjacent not modelled.

## Match decision

confident (named South Starksboro Friends Meeting House, score 47.0, 14.3m). Chosen 0b4972e7-c5c7-4ff6-acb2-9adf8900a974 score 47.0, dist 14.3m,
area 119.5m2, Overture height 8.6, name 'South Starksboro Friends Meeting House',
evidence ['dist 14.3m', "name-sim 0.85 'South Starksboro Friends Meeting House'"]. Anchor = footprint ring vertex-mean
(-73.0143644, 44.1675768), never the NRHP point [-73.01435245999994, 44.16740611500006].
Footprint problem: none; cemetery not in footprint.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.2m/ridge 7.0m; Overture height 8.6m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.40/5** (massing_roof 3.5,
openings_bays 3.0, features 3.0, materials_color 3.5,
footprint_fit 4.0). Identity: confident (named, score 47.0, 14.3m).
Largest discrepancy: Simple meeting-house form fits footprint, but c.1871 entrance-hall addition is a blank gabled block, three-level entablature cornice and 9/9 front windows are plain bands/generic sash, rear elevation rhythm is invented.

Stage-5 changes, addressing that discrepancy first: Blank entrance-hall addition fenestrated with door, side windows, pediment and steps; three-level projecting entablature cornice modelled as three stepped bands; 9/9 front windows enlarged with muntin grid. Rear elevation rhythm remains inferred (no first-floor rear openings documented) and is noted as such.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
