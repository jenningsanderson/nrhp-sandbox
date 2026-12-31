---
nrhp_ref: '80002919'
name: Grassy Butte Post Office
state: north-dakota
county: McKenzie
city: Grassy Butte
address: Off U.S. 85
gers_id: 3e5e1fee-b989-4c78-929d-558788675e49
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Low-pitch pole roof
  fixed and north wall plainer; identity assumptive (2.6m nearest, no name/address) and small roof-edge
  vents add minor clutter.
lon: -103.2469922
lat: 47.39431355
eave_height_m: 2.6
total_height_m: 3.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80002919.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80002919.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80002919
quality:
  verdict: HELD
  score: 3.2
  footprint_fit: 3
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted; Low-pitch pole
    roof fixed and north wall plainer; identity assumptive (2.6m nearest, no name/address) and small roof-edge
    vents add minor clutter.
  sculptor_agent: d25cc829-3da2-4219-a1d3-0fe5ade7ab08
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3
  - 3
  - 3.5
  - 3
sculpt: sculpt.py
anchor:
  lon: -103.2469922
  lat: 47.39431355
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000198cb6cfcfcf59c0c9ee5dde77b24740c6c4419dcdcf59c0996ac1e677b24740e42208a1cdcf59c0d9af3bdd79b2474036ea7cd3cfcf59c00934d8d479b24740198cb6cfcfcf59c0c9ee5dde77b24740
  bbox:
  - -103.2470597
  - 47.3942831
  - -103.2469247
  - 47.394344
publishable: false
---

# 80002919 — Grassy Butte Post Office

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py`
exit 0 on 2026-12-30. Rendered with `pipeline/render_gltf_png.py` and compared
with the nomination photos. **Sculptor only — awaiting independent judge; no
score claimed.**

## Evidence (Section 7 read; Photos pp.1,3,5 viewed (west/south, east/north, wall detail 1979))

- 1914 Ukrainian log/clay-plaster post office: rectangular corner-notched juniper log, wattle-and-daub/clay-straw plaster (later clay-cement over chicken wire), low-pitch pole roof tin/tar/earth/scoria, east-west axis.
- Entries at both ends flanked by tall double-sash windows; single south window, north facade unbroken; west entry sheltered by frame ante-room with shed roof and south door; earth bank insulated north/west walls.
- Photos: pale plaster, white ante-room, small brick chimney.

## Match decision

Chosen 3e5e1fee nearest 2.6m, 10.1x6.6m, size/form convergence with photos; no name evidence, flagged assumptive. Next candidate 23.5m/167m2 rejected as too large/far. Anchor = footprint ring vertex-mean (-103.2469922, 47.39431355), never the
NRHP point (-103.24709075499999, 47.394274229000075). Identity: assumptive nearest (score 37.4, dist 2.6m).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 2.6m/ridge 3.5m low pitch from photos (door scale).
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.

## Stage-5 fix round (2026-12-30)

Roof lowered to a low-pitch pole roof with wider overhang and exposed pole ends; earth-banked north/west walls changed from dark plinth to pale bank; north facade kept unbroken. Assumptive identity remains as judged. Fix folded into clean no-arg `sculpt.py`; `rounds/stage-5.gltf` saved, candidate hash-identical to stage-5, verified `uv run python sculpt.py` exit 0 and rendered vs nomination photos and stage-3 (regression/detail check: regular openings kept, no complexity added without evidence). Verdict unchanged pending re-judge.
