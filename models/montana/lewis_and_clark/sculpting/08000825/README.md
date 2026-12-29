# 08000825 Broadwater, Charles A., House — sculpting candidate (rebuild from scratch, tranche A)

1104 Williams St., Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/08000825.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 819 triangles, 126323 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/08000825.pdf` / `.cache-nrhp-photos/08000825.pdf`
and viewed (contact sheets) where digitized. TEXT-ONLY: Photos PDF is not-digitized placeholder; placement from Section 7, left/right read south/north (inference).

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000825.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000825.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000825
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `4a4a2978-94bc-4095-adf1-865b14eef1ae`, confidence medium, provisional False.
- Sculpt origin (anchor): lon -112.08861240000002, lat 46.6053784
  (models/model-anchors.json, footprint ring vertex-mean,
  verified=False, source conflation/montana-review-queue.json).
- Footprint bbox metres E/N of anchor: x[-4.18, 2.78],
  y[-5.79, 8.69]; ring embedded in `sculpt.py`.
- Footprint mismatch: none recorded in index.

## What improved each round
- Iteration 1 (massing/roof): Shingle-style gable block N-S, central vestibule, rounded sandstone bay, rear turret conical cap, rear porch, dormers.
- Iteration 2 (openings/features/materials): Double doors, circle stained windows, bay arch, south picture + gable casements, turret fixed window.
- Iteration 3 (sculptor refinement): Facade + north sandstone chimneys, belt/cornice bands, turret finial to 11.1 m, granite steps, balustrade.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- NO PHOTO: Photos PDF placeholder; all placement from Section 7 text, left/right read as south/north on east facade - inference labeled.
- FOOTPRINT MISMATCH: Overture/OSM rectangle 6.96x14.48m vs irregular plan; vestibule/bay/turret/cellar projections built per text beyond rectangle.
- Eave 6.1m/ridge 10.0m/finial 11.1m by 2.5-story proportion; ML height 5.44m below eave, generic total 10.19m similar to ridge.
- Garage, well house, granite fence excluded (separate/noncontributing). Scrollwork, octagon-shingle pattern, stained-glass colors simplified.
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

SKIPPED (footprint-held, document only): footprintFit 2.5, candidate nearly twice the narrow footprint width (turret/bay/porch), text-only. No sculpt.py/candidate/render change in round 5; needs rematch/GIS review before any further sculpting.
