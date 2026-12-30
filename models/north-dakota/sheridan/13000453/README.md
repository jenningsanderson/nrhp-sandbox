---
nrhp_ref: '13000453'
name: Clark House
state: north-dakota
county: Sheridan
city: Goodrich
address: 322 McKinley Ave.
gers_id: 15e7a449-eb08-4b9e-8b15-4e625f8a6c4e
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Cross-gambrel/porch/south
  bay now read vs Text-PDF photos, but identity is assumptive 53.4m nearest with live alternatives; blue
  still over-applied to windows.
lon: -100.12654
lat: 47.476322775
eave_height_m: 5.2
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000453.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000453.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000453
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; Cross-gambrel/porch/south
    bay now read vs Text-PDF photos, but identity is assumptive 53.4m nearest with live alternatives;
    blue still over-applied to windows.
  sculptor_agent: d25cc829-3da2-4219-a1d3-0fe5ade7ab08
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3.5
  - 3
  - 2.5
sculpt: sculpt.py
anchor:
  lon: -100.12654
  lat: 47.476322775
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000003b527de7170859c08095e8d1f9bc4740cf222587190859c07a765490fabc4740287ff78e1a0859c052c19778f6bc474094ae4fef180859c0c42055b9f5bc47403b527de7170859c08095e8d1f9bc4740
  bbox:
  - -100.126621
  - 47.4762489
  - -100.126459
  - 47.4763966
publishable: false
---

# 13000453 — Clark House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (Section 7 pp.4-5 read; Text PDF photos pp.14-17 viewed (east facade, south, west, northeast 2013); Photos PDF placeholder)

- 1901 Colonial Revival pressed-concrete-block house, cross gambrel roof, wood fishscale shingles under eaves, concrete sills/lintels, stone foundation.
- East facade: full porch on four rough concrete-block columns, knee wall patterned blocks, large single-pane window with stained-glass transom south of centre, door north, pair of 1/1 above porch, triangular pediment with diamond window.
- South: one-story bay with stained transom, skirt roof, pair of 16/1 windows with rosette/starburst, fishscale; north/west 1/1 windows, rear shed addition. Photos: tan block, bright blue trim/roof edges, brown gambrel.

## Match decision

Reassigned to local nearest 15e7a449 (53.4m, 14.6x7.9m, long axis 71deg matching angled lot SW-NE in Section 7); nd-matches candidates 268m+ rejected as wrong blocks. Identity not confirmed by name/address, flagged. Anchor = footprint ring vertex-mean (-100.12654, 47.476322775), never the
NRHP point (-100.12732222899996, 47.476199302000055). Identity: assumptive nearest by size/angle (local search; nd-matches top-5 are 268m+ score-0).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 5.2m/gambrel top 8.6m from photos (2 stories+porch).
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.

## Stage-5 fix round (2026-12-30)

Blue restricted to trim (stone foundation and porch knee-wall panels de-blued); south one-storey bay with stained transom added and diamond pediment window framed. Assumptive identity (53.4 m) remains as judged. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination photos and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
