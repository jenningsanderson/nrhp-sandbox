---
nrhp_ref: '01000223'
name: Methodist Episcopal Church of Isle La Motte
state: vermont
county: Grand Isle
city: Isle La Motte
address: 67 Church St.
gers_id: 76f24323-6424-4534-900e-a33285a144cf
status: finished
held_reason: null
footprintProblem: none
lon: -73.33756249999999
lat: 44.87692505
eave_height_m: 6.6
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000223.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000223.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000223
quality:
  verdict: PASS
  score: 3.7
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: de5d4c10-35c3-4eed-a41e-8a8bce480e94
  judge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
sculpt: sculpt.py
anchor:
  lon: -73.33756249999999
  lat: 44.87692505
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000bb43ba4985552c008b18e3e41704640108244c99a5552c03701e19e427046408639419b9c5552c0051a6cea3c704640816b38769a5552c0d6c9198a3b7046400bb43ba4985552c008b18e3e41704640
  bbox:
  - -73.3376835
  - 44.876817
  - -73.3374415
  - 44.8770331
publishable: true
---

# 01000223 — Methodist Episcopal Church of Isle La Motte

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by `uv run python sculpt.py` exit 0 on
2026-12-30 and rendered with `pipeline/render_gltf_png.py` against the
nomination photos. **Sculptor only — held pending independent judge; no
score claimed.** footprintProblem: none

## Evidence (nomination Section 7 read; Photos PDF pages viewed as images.)

- 1843 Greek Revival, solid Chazy limestone (light gray, square-cut regular coursing), 2-story 2x3-bay gable-front main block 44x32x25 ft facing south.
- 14 windows: east/west upper 3 stained-glass each + south upper 2, lower 6/6 sash 3 each side; white frames, heavy stone lintels.
- Low-pitch slate gable roof, wide return box cornice/frieze, interior stone chimney at north end.
- 1877 two-stage white clapboard belfry at south end, entablatures, four pedimented gables with louvers; recessed double-leaf centre entry.
- North kitchen ell (1-story white clapboard, steep asphalt gable, brick chimney, 3 contiguous 6/6 each side) + 2-story white shed beyond; photos show ell/shed lower and narrower than main block.

## Match decision

Chosen 76f24323 score109.9 point-in-footprint, name-sim 0.80 'United Methodist Church of Isle La Motte'; outline 21.2x11.4m = main block + north ell/shed. Rejected 6bf76df4 (16.7m, parsonage/neighbour) and distant candidates. Anchor = footprint ring vertex-mean (-73.33756249999999, 44.87692505),
never the NRHP point (-73.33764312699998, 44.87692180400006).

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 6.6m/ridge 8.2m/belfry 11.6m: nomination main block 44x32x25ft, low-pitch slate roof, two-stage belfry in photos; Overture height 9.5m between ridge and belfry.
Gaps/inference: unseen elevations follow the documented rhythm; lettering on
signs/friezes is a plain band, not modelled text; fine ornament is bands/blocks.
