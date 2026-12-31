---
nrhp_ref: '73000188'
name: Munro-Hawkins House
state: vermont
county: Bennington
city: Shaftsbury Center
address: 0.5 mi. S of Shaftsbury Center on U.S. 7
gers_id: 09d0a918-b768-447f-9f29-ff65c3484116
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; West centre pediment,
  shuttered bays, pedimented gable ends and dormered fenestrated rear ell now read against photos 1/3.
  Remaining: giant fluted Ionic pilasters, fanlight entry with paired Ionic columns and Palladian window
  above are illegible, semi-circular gable windows/modillion cornices do not read, roof reads hip-like,
  and chimneys remain small.'
lon: -73.20837275
lat: 42.9565825
eave_height_m: 7.2
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73000188.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73000188.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73000188
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; West centre pediment,
    shuttered bays, pedimented gable ends and dormered fenestrated rear ell now read against photos 1/3.
    Remaining: giant fluted Ionic pilasters, fanlight entry with paired Ionic columns and Palladian window
    above are illegible, semi-circular gable windows/modillion cornices do not read, roof reads hip-like,
    and chimneys remain small.'
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: footprint merges main block and rear ell
sculpt: sculpt.py
anchor:
  lon: -73.20837275
  lat: 42.9565825
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000090000008b3f40ad584d52c0ac3d473f757a45405cd2acc7584d52c0d82ac1e2707a4540e620e868554d52c008814bb6707a45400ab2af86554d52c058303bd56b7a45405e407969544d52c07677f8c66b7a45406417563b544d52c0dd6bf761737a4540daff006b554d52c0e9a3e771737a4540e004f060554d52c006137f14757a45408b3f40ad584d52c0ac3d473f757a4540
  bbox:
  - -73.2085437
  - 42.9564141
  - -73.2082661
  - 42.9567031
publishable: false
---

# 73000188 — Munro-Hawkins House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 252371b79ceefea5a7bd61c4c011c4be), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- 2-story T-shaped frame house, main block 5 bays wide x 2 deep, clapboard, pedimented gable ends with semi-circular windows, modillioned cornices (Sec.7).
- Giant fluted Ionic pilasters and centre pediment on west facade, fanlight entry with paired Ionic columns, Palladian window above; 1.5-story dormered rear ell east; two interior chimneys.

## Match decision

matched score 52.1, 12.9m, exact name, 2 floors. Footprint problem: footprint merges main block and rear ell.
Anchor = footprint ring vertex-mean (-73.20837275, 42.9565825), never the NRHP point.
Eave 7.2m, total 9.5m; Overture height 9.5.

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.90/5** (massing_roof 3,
openings_bays 2.5, features 2.5, materials_color 3.5,
footprint_fit 3). Largest discrepancy: West facade identity is lost: giant fluted Ionic pilasters, centre pediment, fanlight entry with paired Ionic columns and Palladian window above are absent, 5x2-bay shuttered fenestration is sparse slits, pedimented gable ends with semi-circular windows/modillioned cornices do not read, dormered rear ell is a blank box and chimneys are tiny.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): West facade identity restored: giant fluted Ionic pilasters with capitals, centre pediment with entablature and tympanum disc, fanlight entry flanked by paired Ionic columns, Palladian window above, and shuttered sash in the west bays. Pedimented gable ends given entablature, modillion brackets and semi-circular gable windows with regular end fenestration; dormered rear ell fenestrated with dormers on both slopes; chimneys enlarged.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 252371b79ceefea5a7bd61c4c011c4be). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
