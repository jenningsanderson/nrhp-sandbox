---
nrhp_ref: '14001141'
name: Abbott Memorial Library
state: vermont
county: Windsor
city: Pomfret
address: 15 Library St.
gers_id: c7648d5f-45f0-48ea-b9bf-535bbc389833
status: held
held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Stage-5 fix verified:
  red slate roof darkened against brick, dormers slimmed, pedimented entry porch with fanlight and paired
  columns, ridge cresting, acroteria, terra-cotta band. Still held: dormers remain chunky and roof dominates;
  mean below pass bar.'
lon: -72.53926875
lat: 43.6651301
eave_height_m: 4.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001141.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001141.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001141
quality:
  verdict: HELD
  score: 3.3
  footprint_fit: 4
  held_reason: 'below judge pass bar (mean 3.3, verdict HELD); ships with quality noted; Stage-5 fix verified:
    red slate roof darkened against brick, dormers slimmed, pedimented entry porch with fanlight and paired
    columns, ridge cresting, acroteria, terra-cotta band. Still held: dormers remain chunky and roof dominates;
    mean below pass bar.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3
  - 4
footprint_problem: none major
sculpt: sculpt.py
anchor:
  lon: -72.53926875
  lat: 43.6651301
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000070f72812822252c070de495524d54540285998cf832252c0946c753925d545402d89fdaf842252c0603711a221d5454076278ef2822252c03da9e5bd20d5454070f72812822252c070de495524d54540
  bbox:
  - -72.5393486
  - 43.6650617
  - -72.5391889
  - 43.6651985
publishable: false
---

# 14001141 — Abbott Memorial Library

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing/footprint lock), `stage-2.gltf`
(identity/openings), `stage-3.gltf` (materials/refinement candidate; no
stage-4, judge gate). Stage-5 = candidate (fix round, pending re-judge); stage-3 was the judged candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Nomination Text/Photos PDFs fetched sequentially cache-first from NPS into
`cache-windsor` (132 files, no 429); Section 7 read and photos viewed where
digitized - placeholder PDFs and substitute sources are labelled in Evidence.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (Section 7 + photos)

- Queen Anne/Colonial Revival one-story brick library, granite/terra cotta trim, modest rectangular form, raised fieldstone foundation with brownstone water table (Section 7).
- Dominating hipped roof square-butt red slate, overhanging boxed eaves, hipped dormers north/south, paired front-gabled dormers west.
- Paired classic columns with entablature, pedimented entry porch, fanlight, ornamental sash, roof cresting/acroteria. Photos in Text PDF.

## Match decision

confident (named, point-in-footprint, score 115). Chosen c7648d5f-45f0-48ea-b9bf-535bbc389833 score 115.0, dist 0.0m,
area 117.4m2, Overture height 8.7, name 'Abbott Memorial Library',
evidence ['point-in-footprint', 'dist 0.0m', "name-sim 1.00 'Abbott Memorial Library'"]. Anchor = footprint ring vertex-mean
(-72.53926875, 43.6651301), never the NRHP point [-72.53922499999999, 43.66512300000005].
Footprint problem: none major.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.6m/hip 8.2m tall single story; Overture height 8.7m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.80/5** (massing_roof 3, openings_bays 2.5, features 2, materials_color 2.5, footprint_fit 4).
Largest discrepancy: Hipped roof/dormers/porch present but roof and walls are the same red (red slate vs brick not distinguished), dormers chunky blocks, entry porch hip-roofed with no pediment/fanlight/paired columns legible, cresting/acroteria/terra-cotta trim absent.

Stage-5 changes, addressing that discrepancy first: red slate roof darkened against the brick, dormers slimmed, pedimented entry porch with entablature, fanlight and paired columns, ridge cresting, corner acroteria and terra-cotta trim band. Windows/doors now dark glass (accent) unless noted; no unevidenced complexity added beyond Section 7/photos/substitute sources cited above, and stage-3 openings/massing retained except where the judge flagged them (regression pass). `candidate.gltf` verified identical to `rounds/stage-5.gltf` after a no-arg `uv run python sculpt.py` run. **Verdict pending independent re-judge; stage-3 scores above kept, no new score claimed, status unchanged (held).**
