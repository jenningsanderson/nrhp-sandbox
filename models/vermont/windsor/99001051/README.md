---
nrhp_ref: '99001051'
name: Dewey House
state: vermont
county: Windsor
city: Hartford
address: 173 Deweys Mills Rd.
gers_id: ca03e3f0-52b9-47b5-b61e-dbc5ef3466f7
status: held
held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Wraparound arched
  porch with returns, enlarged cross-gable dormers, shutters, partition, basement band and shed now read,
  no regression; still held: main/ell remain oversized merged blocks, east elevation has a glass-wall
  grid not in photos, porch arches solid dark.'
lon: -72.40473511
lat: 43.641755620000005
eave_height_m: 7.0
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99001051.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99001051.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99001051
quality:
  verdict: HELD
  score: 2.8
  footprint_fit: 2
  held_reason: 'below judge pass bar (mean 2.8, verdict HELD); ships with quality noted; Wraparound arched
    porch with returns, enlarged cross-gable dormers, shutters, partition, basement band and shed now
    read, no regression; still held: main/ell remain oversized merged blocks, east elevation has a glass-wall
    grid not in photos, porch arches solid dark.'
  sculptor_agent: e67b17cf-61fd-4561-8360-4c11ab02a9df
  judge_agent: independent judge (judge-windsor-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3
  - 3
  - 3
  - 3
  - 2
footprint_problem: footprint merges main+ell+additions; sub-blocks modelled, flagged
sculpt: sculpt.py
anchor:
  lon: -72.40473511
  lat: 43.641755620000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000b0000000d350a49e61952c035e03d5123d24540d24d0757e51952c06bc5ed8623d245409604a8a9e51952c01cc0119326d245400dd649c7e61952c0ecdf505326d24540d74cbed9e61952c06f48a30227d245401234c1cbe71952c03a63f3cc26d2454060ff1ab5e71952c064ce33f625d2454082fdd7b9e91952c052071e8425d24540ca671e65e91952c05a187d6022d2454066385442e61952c09bbf531223d245400d350a49e61952c035e03d5123d24540
  bbox:
  - -72.4048905
  - 43.6416741
  - -72.4046228
  - 43.6418155
publishable: false
---

# 99001051 — Dewey House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; independently judged HELD, mean 2.4/5,
see `JUDGE.md`; no stage-4 geometry, judge gate), `stage-5.gltf` (fix round
addressing the judge's largest discrepancy). Stage-5 = candidate, verified by
`rm candidate.gltf && uv run python sculpt.py` exit 0 and candidate ==
`rounds/stage-5.gltf` hash match on 2026-12-30; regression/detail pass against
stage 3 / nomination evidence (render sample + bounds/hash audit). **Stage-5 fix applied —
awaiting independent re-judge; no self-score claimed.**

## Evidence (Section 7 + photos)

- 2.5-story clapboard house front-gabled main block, ell, porches, attached shed, fifteen rooms (Section 7).
- 1876 footprint 2.5-story 3x3-bay front-gabled main + 2.5-story 5x2-bay east ell; roof raised, gabled/shed dormers west, east gable block added.
- One-story west porch projects 8ft street, asphalt porch roofs, stone/brick basement. Photos viewed.

## Match decision

confident-ish (nearest 4.5m, score 35.5). Chosen ca03e3f0-52b9-47b5-b61e-dbc5ef3466f7 score 35.5, dist 4.5m,
area 231.4m2, Overture height 4.486430644989014, name None,
evidence ['dist 4.5m']. Anchor = footprint ring vertex-mean
(-72.40473511, 43.641755620000005), never the NRHP point [-72.40490517399996, 43.64164230700004].
Footprint problem: footprint merges main+ell+additions; sub-blocks modelled, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 7.0m/ridge 10.4m; Overture height 4.5m ML error ignored.
4. Judge gate (stage 3, HELD mean 2.4/5): largest discrepancy in `JUDGE.md`.
5. Fix round: Wraparound porch built along the west front with south and north returns (arched openings between columns, rails, brackets) replacing the small west slab, cross-gable dormers enlarged on the west roof with a south dormer on the east ell, shutters on the front sash, main/ell partition, stone/brick basement band and attached shed distinguished in trim.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.
