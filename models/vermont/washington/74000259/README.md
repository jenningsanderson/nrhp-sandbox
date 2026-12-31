---
nrhp_ref: '74000259'
name: Athenwood and Thomas W. Wood Studio
state: vermont
county: Washington
city: Montpelier
address: 41 and 39 Northfield St.
gers_id: 3727fef2-cf80-4c08-a247-12a9b4674e64
status: held
held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Steep intersecting
  cross-gables, gabled enclosed porch, corner bay and larger four-gabled cupola fix the stage-3 hip-mass
  discrepancy with no massing regression vs stage-3 render/photo; still held because identity is assumptive,
  the Wood Studio second structure remains unmodelled, diamond-pane discs/ogee trim read as crude dark
  shapes, and windows remain sparse tall slashes.
lon: -72.5790028
lat: 44.25598255
eave_height_m: 4.8
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74000259.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74000259.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74000259
quality:
  verdict: HELD
  score: 2.7
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 2.7, verdict HELD); ships with quality noted; Steep intersecting
    cross-gables, gabled enclosed porch, corner bay and larger four-gabled cupola fix the stage-3 hip-mass
    discrepancy with no massing regression vs stage-3 render/photo; still held because identity is assumptive,
    the Wood Studio second structure remains unmodelled, diamond-pane discs/ogee trim read as crude dark
    shapes, and windows remain sparse tall slashes.
  sculptor_agent: 5a3ece80-c156-45e5-a04b-326a7284145a
  judge_agent: independent judge (judge-washington-b.json, stage 3)
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.5
  - 3.0
  - 2.5
  note: ship everything, quality noted; iterate up to 10 while improving
footprint_problem: two-structure nomination, only Athenwood modelled; studio footprint not defensibly
  separable, flagged
sculpt: sculpt.py
anchor:
  lon: -72.5790028
  lat: 44.25598255
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000700000070fa69920e2552c048c55ad7c3204640e658de550f2552c09015fc36c42046408190d1a60f2552c0aebe15e4c22046402f2581bc0d2552c067b62bf4c1204640352d0cec0c2552c0f4c0c760c5204640113ae8120e2552c05fb939f0c520464070fa69920e2552c048c55ad7c3204640
  bbox:
  - -72.5790803
  - 44.255919
  - -72.5789137
  - 44.2560406
publishable: false
---

# 74000259 — Athenwood and Thomas W. Wood Studio

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings), `stage-3.gltf` (materials/refinement; judged HELD, mean 2.3, see `JUDGE.md`), `stage-5.gltf` (fix round addressing the judge's largest discrepancy; no stage-4, judge gate). Stage-5 = candidate, verified by `rm candidate.gltf && uv run python sculpt.py` exit 0 on 2026-12-30 and rendered with `pipeline/render_gltf_png.py` against the nomination evidence (regression check in `JUDGE.md`). **Pending independent re-judge; no stage-5 score claimed. Status held.**

## Evidence (Section 7 + photos)

- Athenwood: small 1.5-story Rural Gothic cottage, flat stone slab foundation, board-and-batten sheathing, enclosed entrance porch projecting from east front suggesting cruciform plan, window bay truncating northern front corner (nomination description).
- Three large gables (front and each side) dominate silhouette; asphalt shingle roof; originally four-gabled cupola at gable intersection; wings north and south at rear.
- Diamond-paned double-hung windows, French doors to porch roof, carved ogee hoodmoulds. Thomas W. Wood Studio is second small structure; footprint modelled is Athenwood, studio not separately footprinted.

## Match decision

reassigned-assumptive: nearest footprint 3727fef2 at 12.7m, 91m2, tall height 10.9m matching steep-gabled cottage; larger 242m2 candidate 27.9m rejected as merged/neighbour. Chosen 3727fef2-cf80-4c08-a247-12a9b4674e64 score 27.3, dist 12.7m,
area 91.4m2, Overture height 10.877164840698242, name None,
evidence ['dist 12.7m']. Anchor = footprint ring vertex-mean
(-72.5790028, 44.25598255), never the NRHP point [-72.57921442799994, 44.25588588800008].
Footprint problem: two-structure nomination, only Athenwood modelled; studio footprint not defensibly separable, flagged.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: palette/texture in `sculpt.py`; Eave 4.8m/gable top 8.6m, cupola to 10.6m; Overture height 10.9m.
Gaps/inference: unseen elevations follow the documented rhythm; lettering/signage
not modelled; colours from text where stated, otherwise period-typical and
flagged for the judge. No Mapillary used.

## Stage-5 fix

Rebuilt the roof as steep intersecting cross-gables (main + front cross-gable) instead of hip-like masses; enclosed entrance porch now gabled with door and diamond-pane disc windows; added the corner window bay truncating the northern front corner, Gothic windows with ogee hoodmould trim on the front, stone slab foundation band, and a larger four-gabled cupola with finial at the gable intersection. Wood Studio remains unmodelled: no defensibly separable footprint, flagged unchanged. Panelized walls/openings and stage-5 material write fix the window-slash / double-darkened wall rendering. Candidate bytes 176861, sha256 1bdfb5941fb3d188ec42f65ed3d99959a400b2ab53f1796df543d995db4241ab.
