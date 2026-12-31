---
nrhp_ref: '75000146'
name: College Hall
state: vermont
county: Washington
city: Montpelier
address: Vermont College campus, Ridge St.
gers_id: b72a3818-e81c-4fca-aa13-97801bd15221
status: held
held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Steep mansard tiers
  with dormer rows, full-height entrance pavilions, overscaled chapel windows, quoins and modillions fix
  the stage-3 plain-hip discrepancy; cruciform massing and dense 11-bay rhythm read with no regression.
  Still held below pass bar: mansard caps are flat grey slabs, dormers/pavilions are plain, and chapel-window/quoins
  detail is coarse at render scale.'
lon: -72.567648675
lat: 44.2551595875
eave_height_m: 13.8
total_height_m: 19.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000146.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000146.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000146
quality:
  verdict: HELD
  score: 3.4
  footprint_fit: 3.5
  held_reason: 'below judge pass bar (mean 3.4, verdict HELD); ships with quality noted; Steep mansard
    tiers with dormer rows, full-height entrance pavilions, overscaled chapel windows, quoins and modillions
    fix the stage-3 plain-hip discrepancy; cruciform massing and dense 11-bay rhythm read with no regression.
    Still held below pass bar: mansard caps are flat grey slabs, dormers/pavilions are plain, and chapel-window/quoins
    detail is coarse at render scale.'
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: independent judge (judge-washington-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.5
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: footprint is cruciform simplified to two crossing blocks; mansard approximated with
  hip roofs, flagged
sculpt: sculpt.py
anchor:
  lon: -72.567648675
  lat: 44.2551595875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000900000007c5a05d4f2452c0a338ec63aa20464051476c1c562452c0d6f14ef4af2046400e21f829582452c0733e86d8aa204640e0bc38f1552452c074e89903a920464009af134d562452c0515a6e1fa8204640404173e7532452c02857c224a62046400529c297532452c0f2b391eba6204640b3785677512452c05294f029a520464007c5a05d4f2452c0a338ec63aa204640
  bbox:
  - -72.5678811
  - 44.2550404
  - -72.5673441
  - 44.2553697
publishable: false
---

# 75000146 — College Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings), `stage-3.gltf` (materials/refinement; judged HELD, mean 3.1, see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 render attempted with `pipeline/render_gltf_png.py` but timed out under parallel load on this large panelized model (regression check in `JUDGE.md`). **Pending independent re-judge; no stage-5 score claimed. Status held.**

## Evidence (Section 7 + photos)

- College Hall: rigidly symmetrical 4-story mansard-roofed brick building, cruciform plan, long axis c.58x119ft, short axis c.40x74ft projecting c.6.5ft higher, 3 stories with double-height chapel (nomination description).
- Common-bond brick, rubblestone foundation with granite blocks, asphalt mansard, round-arched 6/6 windows floors 1/4, segmental floors 2/3, overscaled 16/12 chapel windows on short-axis ends.
- 11-bay long elevations, 5-bay ends, centre entrance pavilions full height, 2-story mansard towers on short-axis pavilions, brick quoins/entablature/modillion cornice.

## Match decision

confident (named College Hall, 2.6m, score 62.4). Chosen b72a3818-e81c-4fca-aa13-97801bd15221 score 62.4, dist 2.6m,
area 811.0m2, Overture height 20.5, name 'College Hall',
evidence ['dist 2.6m', "name-sim 1.00 'College Hall'"]. Anchor = footprint ring vertex-mean
(-72.567648675, 44.2551595875), never the NRHP point [-72.56746451799995, 44.255276147000075].
Footprint problem: footprint is cruciform simplified to two crossing blocks; mansard approximated with hip roofs, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Long-axis eave 13.8m/top 17.6m, short axis 15.4/19.0m, towers to 21.4m; Overture height 20.5m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 fix

Mansards rebuilt as steep mansard tiers with caps and regular dormer rows on the long and short axes instead of plain hip roofs; full-height centre entrance pavilions with pedimented gables, doors and tall arched windows added front and rear; overscaled arched chapel windows added to both short-axis ends; brick quoins at the corners and modillion brackets under the cornice added, keeping the 11-bay long / 5-bay end rhythm. Panelized walls/openings and stage-5 material write fix the window-slash / double-darkened wall rendering. Candidate bytes 1095160, sha256 e172432a2256e158306518cce77fe39e67109975b537c89bb8040f623ec339dc.
