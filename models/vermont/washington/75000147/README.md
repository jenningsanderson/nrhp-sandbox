---
nrhp_ref: '75000147'
name: Italian Baptist Church
state: vermont
county: Washington
city: Barre
address: 10 N. Brook St.
gers_id: e579803b-e214-4298-9f8f-ff628c561bd8
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Granite facade
  now reads: paired Doric columns, engaged pilasters, pedimented parapet with Palladian window, steps
  and rusticated base fix the stage-3 grey-slab discrepancy with no regression; still held because the
  recessed entrance renders as a jagged dark void, side windows are rectangular rather than four round-headed,
  triglyph frieze barely reads, and the footprint is merged/oversize.'
lon: -72.50819901666667
lat: 44.203656241666664
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75000147.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75000147.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75000147
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2.5
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Granite facade
    now reads: paired Doric columns, engaged pilasters, pedimented parapet with Palladian window, steps
    and rusticated base fix the stage-3 grey-slab discrepancy with no regression; still held because the
    recessed entrance renders as a jagged dark void, side windows are rectangular rather than four round-headed,
    triglyph frieze barely reads, and the footprint is merged/oversize.'
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: independent judge (judge-washington-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 3.0
  - 3.0
  - 2.5
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: footprint larger/merged than 39x73ft (264m2); church modelled inside footprint at documented
  scale, flagged
sculpt: sculpt.py
anchor:
  lon: -72.50819901666667
  lat: 44.203656241666664
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000d000000f58b6dad8a2052c01b800d88101a46400ec63eb7862052c03bbfcd870c1a46403f366ed6852052c069519fe40e1a4640dfa06241862052c069dbd5500f1a4640c7a64bb5852052c08736001b101a464009b07e22852052c0d9429083121a4640b0f4eb98842052c0b56cad2f121a46400a9c114a842052c0fc1873d7121a4640c28defe6842052c0b50a5174131a4640fd8e9724852052c06254ade0121a4640d85020a2872052c09c381499141a4640bad51819892052c0087f750b131a4640f58b6dad8a2052c01b800d88101a4640
  bbox:
  - -72.5084642
  - 44.2035074
  - -72.5080743
  - 44.2037536
publishable: false
---

# 75000147 — Italian Baptist Church

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings), `stage-3.gltf` (materials/refinement; judged HELD, mean 2.3, see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and rendered with `pipeline/render_gltf_png.py` against the nomination evidence (regression check in `JUDGE.md`). **Pending independent re-judge; no stage-5 score claimed. Status held.**

## Evidence (Section 7 + photos)

- Italian Baptist Church: one story 39x73ft rectangular, granite block foundation, brick veneer over balloon frame, slate gable roof (nomination description).
- Monumental east Brook Street facade: pair of central turned granite Doric columns flanked by engaged pilasters, five granite steps to recessed entrance, rusticated granite lower wall, smooth granite panels above, triglyph frieze, high pedimented wood parapet with Palladian window.
- Side elevations four round-headed 2/2 windows flanked by standard windows, rusticated granite sills.

## Match decision

reassigned by name: e579803b named 'Italian Baptist Church' at 46.7m, 418m2; nearer Beverage Baron footprint rejected as neighbour. Chosen e579803b-e214-4298-9f8f-ff628c561bd8 score 25.0, dist 46.7m,
area 417.7m2, Overture height 5.054428577423096, name 'Italian Baptist Church',
evidence ["name-sim 1.00 'Italian Baptist Church'"]. Anchor = footprint ring vertex-mean
(-72.50819901666667, 44.203656241666664), never the NRHP point [-72.50900908199998, 44.203780669000025].
Footprint problem: footprint larger/merged than 39x73ft (264m2); church modelled inside footprint at documented scale, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.6m/ridge 8.8m, parapet pediment to 8.6m; Overture height 5.1m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 fix

Monumental granite facade rebuilt to read: rusticated lower wall, smooth granite panels, triglyph frieze, pedimented parapet with Palladian window and sidelights, pair of large turned Doric columns flanked by engaged pilasters, recessed entrance and five granite steps to the street; side elevations corrected to four regular round-headed arched windows each. Panelized walls/openings and stage-5 material write fix the window-slash / double-darkened wall rendering. Candidate bytes 219595, sha256 edc57695db5a1367d4d311466cdd69059ce4d3066e74001398b071510baa2f45.
