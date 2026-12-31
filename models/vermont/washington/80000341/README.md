---
nrhp_ref: '80000341'
name: East Village Meetinghouse
state: vermont
county: Washington
city: East Montpelier
address: U.S. 2 and U.S. 14
gers_id: 2f340536-f269-4b38-ac37-0eea89e29702
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; 4x4-bay plan, slender
  white three-stage spire, paired Christian doors and four tall regular side windows fix the stage-3 long-thin/truncated-pyramid
  discrepancy with no regression; still held because the triangular gable vent renders as a round disc,
  front gallery windows are undersized, and the corrected plan no longer fills the long-thin footprint.
lon: -72.4874331
lat: 44.2719255
eave_height_m: 5.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80000341.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80000341.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80000341
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; 4x4-bay plan,
    slender white three-stage spire, paired Christian doors and four tall regular side windows fix the
    stage-3 long-thin/truncated-pyramid discrepancy with no regression; still held because the triangular
    gable vent renders as a round disc, front gallery windows are undersized, and the corrected plan no
    longer fills the long-thin footprint.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: independent judge (judge-washington-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.5
  - 2.5
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: footprint 22.6x7.6m long-thin vs 4x4 bays; modelled full footprint with steeple at
  centre, flagged
sculpt: sculpt.py
anchor:
  lon: -72.4874331
  lat: 44.2719255
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000006ab125f52f1f52c0689192c3cc224640b0822914331f52c0539e2facd1224640090d0e40341f52c066e14625d0224640c33b0a21311f52c07ad4a93ccb2246406ab125f52f1f52c0689192c3cc224640
  bbox:
  - -72.4875641
  - 44.2718273
  - -72.4873021
  - 44.2720237
publishable: false
---

# 80000341 — East Village Meetinghouse

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings), `stage-3.gltf` (materials/refinement; judged HELD, mean 2.4, see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and rendered with `pipeline/render_gltf_png.py` against the nomination evidence (regression check in `JUDGE.md`). **Pending independent re-judge; no stage-5 score claimed. Status held.**

## Evidence (Section 7 + photos)

- East Village Meetinghouse (Old Brick Church): Greek Revival gabled 1.5-story 4x4-bay main block, recessed steeple astride ridge, eight-course American bond brick, granite block foundation (nomination description).
- South front two 12/8 windows flanking pair of six-panel Christian doors, granite lintels; four second-story windows; recessed triangular gable panel with triangular louvered vent, wide cornice returns.
- Four tall side windows, two rear, stained-glass memorial windows; three-stage central steeple.

## Match decision

confident (nearest footprint 3.8m, score 36.2). Chosen 2f340536-f269-4b38-ac37-0eea89e29702 score 36.2, dist 3.8m,
area 173.8m2, Overture height None, name None,
evidence ['dist 3.8m']. Anchor = footprint ring vertex-mean
(-72.4874331, 44.2719255), never the NRHP point [-72.48733633099994, 44.27195204600008].
Footprint problem: footprint 22.6x7.6m long-thin vs 4x4 bays; modelled full footprint with steeple at centre, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.8m/ridge 9.2m, steeple to 17.4m; no Overture height.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 fix

Long-thin block corrected to a 4x4-bay meetinghouse plan inside the footprint; steeple rebuilt as a slender white three-stage spire (square base, octagonal stage, tall spire/finial) instead of a truncated brick pyramid; paired Christian doors, flanking/gallery windows, triangular gable vent panel and wide cornice returns added on the gable front, four tall side windows regularised. Panelized walls/openings and stage-5 material write fix the window-slash / double-darkened wall rendering. Candidate bytes 151896, sha256 ce198d7d45589a31af9cab8f82e64c773c1ad7bb0fe93600829276c33f8b2226.
