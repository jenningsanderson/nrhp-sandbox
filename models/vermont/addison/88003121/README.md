---
nrhp_ref: '88003121'
name: Monkton Borough Baptist Church
state: vermont
county: Addison
city: Monkton
address: Town Hwy. 1
gers_id: f362528f-7cf9-46f8-a195-ad8587d49a71
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Walls pulled inside
  footprint, projecting pediment on four monumental Doric columns with triglyph entablature, three round-arched
  doors and louvered belfry fix the stage-3 slab-on-thin-columns discrepancy; still held because identity
  is reassigned 107.1m from the point (fit 2.5) and the belfry remains a generic stacked tower.
lon: -73.13532735
lat: 44.231493799999996
eave_height_m: 7.0
total_height_m: 18.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88003121.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88003121.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88003121
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Walls pulled inside
    footprint, projecting pediment on four monumental Doric columns with triglyph entablature, three round-arched
    doors and louvered belfry fix the stage-3 slab-on-thin-columns discrepancy; still held because identity
    is reassigned 107.1m from the point (fit 2.5) and the belfry remains a generic stacked tower.
  sculptor_agent: addison-sculptor-2026-12-30
  judge_agent: independent judge-addison-b (stage 3, did not sculpt)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  - 2.5
footprint_problem: weak match reassessed
sculpt: sculpt.py
anchor:
  lon: -73.13532735
  lat: 44.231493799999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000033445f8ba74852c0d0e91e7ea31d464050f81164a94852c06419879fa41d46405bfcb7dcaa4852c03d505daf9f1d46403e480504a94852c0a920f58d9e1d464033445f8ba74852c0d0e91e7ea31d4640
  bbox:
  - -73.1354286
  - 44.2314012
  - -73.1352261
  - 44.2315864
publishable: false
---

# 88003121 — Monkton Borough Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (`rounds/stage-5.gltf` identical to `candidate.gltf` after a no-arg `python3 sculpt.py` run, verified 2026-12-30). Section 7 read from `cache-addison` (Text/Photos PDFs fetched sequentially from NPS; Photos PDF cached where digitized, placeholder noted in tranche where not).
**Stage-3 independent judge: HELD (see JUDGE.md); stage-5 fix applied, pending independent re-judge; no new score claimed.**

## Evidence (Section 7 / nomination materials)

- Monkton Borough Baptist Church 1811: large 2-story Federal wood frame, 5 bays wide/deep, projecting pediment on four monumental Doric columns, three round-arched doors (Sec.7 via survey).
- Triglyph entablature, 1854 one-tier belfry with spire, sheet-metal gable roof.

## Match decision

reassigned: chosen f362528f 16x15.2m rectangle at address; top candidate merged complex. Chosen f362528f-7cf9-46f8-a195-ad8587d49a71 score 0.0, dist 107.1m,
area 178.2m2, Overture height 8.5, name None,
evidence []. Anchor = footprint ring vertex-mean
(-73.13532735, 44.231493799999996), never the NRHP point [-73.13658446599999, 44.231944387000055].
Footprint problem: weak match reassessed.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 / nomination materials (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/ridge 10.4m/belfry 18.0m; Overture height 15.0m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 3.00/5** (massing_roof 3.0,
openings_bays 3.0, features 3.0, materials_color 3.5,
footprint_fit 2.5). Identity: reassigned (score 0.0, dist 107.1m).
Largest discrepancy: Identity reassigned 107.1m from point and walls area exceeds the 178m2 footprint; projecting pediment is a slab on thin columns rather than four monumental Doric columns, triglyph entablature and three round-arched doors are weak, belfry is a generic stacked tower.

Stage-5 changes, addressing that discrepancy first: Walls pulled inside the footprint (14x13 m); projecting pediment now carried on four monumental Doric columns with plinths/capitals and a triglyph-block entablature; three round-arched doors in trim surrounds replace the single generic door; belfry given louvered arch openings on all faces and a tapered spire tip. Identity reassigned at 107.1 m as flagged.

Regression/detail pass vs stage 3: documented bay rhythm and regular sash
retained; no unevidenced complexity added beyond the judge discrepancy and
Section 7 evidence above. `candidate.gltf` verified identical to
`rounds/stage-5.gltf` after a no-arg run. **Verdict pending independent
re-judge; stage-3 scores above kept, no new score claimed, status held.**
