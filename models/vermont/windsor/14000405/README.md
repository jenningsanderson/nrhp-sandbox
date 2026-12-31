---
nrhp_ref: '14000405'
name: Parker, Aaron Jr. and Susan, Farm
state: vermont
county: Windsor
city: Cavendish
address: 1715 Brook Rd.
gers_id: 83e5daa5-8fef-4cd3-b911-e28dd864096c
status: held
held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Stage-5 fix verified:
  paired six-pane gable-peak windows on both ends, blind arches, door transom/surround, brick chimneys;
  brick 5x2 Federal massing reads. Still held: blind arches faint, Flemish/common-bond distinction absent,
  assumptive polygon identity.'
lon: -72.61161305
lat: 43.416862825
eave_height_m: 5.8
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000405.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000405.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000405
quality:
  verdict: HELD
  score: 3.0
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 3.0, verdict HELD); ships with quality noted; Stage-5 fix verified:
    paired six-pane gable-peak windows on both ends, blind arches, door transom/surround, brick chimneys;
    brick 5x2 Federal massing reads. Still held: blind arches faint, Flemish/common-bond distinction absent,
    assumptive polygon identity.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3.5
  - 2.5
footprint_problem: assumptive within farm polygon; size/plan converge, flagged
sculpt: sculpt.py
anchor:
  lon: -72.61161305
  lat: 43.416862825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000e842f68b232752c08e7406465eb54540bd19355f252752c0a00d0a945eb545405e8429ca252752c0b576363f59b5454088adeaf6232752c0389d09f258b54540e842f68b232752c08e7406465eb54540
  bbox:
  - -72.6116815
  - 43.4167769
  - -72.6115446
  - 43.4169488
publishable: false
---

# 14000405 — Parker, Aaron Jr. and Susan, Farm

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Federal brick farmhouse, five-bay by two-bay symmetrical massing, Flemish-bond front/common-bond elsewhere, slate roof, stone/brick materials (Section 7).
- Centered doorway multi-pane transom, blind arches, gable-peak paired six-pane windows flanking chimneys, rear three-bay elevation with gang windows.
- Earlier small timber house and farm outbuildings separate, not modelled. Photos in Text PDF.

## Match decision

weak polygon reassigned: 83e5daa5 (165m2, 18.2x9m rect) is brick house; top 10.5m2 candidate is shed, rejected. Chosen 83e5daa5-8fef-4cd3-b911-e28dd864096c score 30.0, dist 150.7m,
area 165.2m2, Overture height 5.6, name None,
evidence ['polygon-overlap 1.00']. Anchor = footprint ring vertex-mean
(-72.61161305, 43.416862825), never the NRHP point [-72.60992434836929, 43.41760717011552].
Footprint problem: assumptive within farm polygon; size/plan converge, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.8m/ridge 8.4m from 2 stories; Overture height 5.6m under-read.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.60/5** (massing_roof 3, openings_bays 2.5, features 2, materials_color 3, footprint_fit 2.5).
Largest discrepancy: Brick 5x2 Federal massing reads but gable-peak paired six-pane windows flanking chimneys become single arched windows, blind arches/transom absent, chimneys render pale stone not brick, door grey; assumptive polygon identity.

Stage-5 changes, addressing that discrepancy first: paired six-pane gable-peak windows on both gable ends replacing the single arched window, blind arches on the front, door transom and surround (chimneys now brick). Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
