# 100006699 Shaw’s Best Factory — sculpting candidate (rebuild from scratch, tranche A)

426 ½ Harrison Ave., Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/100006699.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 229 triangles, 40438 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/100006699.pdf` / `.cache-nrhp-photos/100006699.pdf`
and viewed (contact sheets) where digitized. NPS Text+Photos both 1,965-byte PNG placeholders (not digitized); index evidence from Historic Montana summary + nomination/historic photos.
- "stone carriage house in 1890 (Historic Montana nomination summary)"
- "remodeled it into a food processing factory (Historic Montana)"
- "View of alley facade, north elevation looking south (nomination photo caption via Historic Montana)"
- "never made alterations to the second floor (Historic Montana)"

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100006699.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100006699.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/100006699
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `3dbac2eb-a25f-4d3d-9518-2f5090855789`, confidence medium, provisional False.
- Sculpt origin (anchor): lon -112.0462869, lat 46.59122522
  (models/model-anchors.json, footprint ring vertex-mean,
  verified=True, source conflation/montana-review-queue.json).
- Footprint bbox metres E/N of anchor: x[-5.68, 3.82],
  y[-5.46, 3.65]; ring embedded in `sculpt.py`.
- Footprint mismatch: No footprint mismatch identified: 9.4x9.0m square Overture/OSM footprint used as-is and matches photographed stone carriage house; height mismatch instead - manifest total 4.76m rejected vs photographed steep hip roof (ridge 7.3m).

## What improved each round
- Iteration 1 (massing/roof): Stone square block steep hip, north dormer.
- Iteration 2 (openings/features/materials): North carriage door + segmental-arch transom (no other north openings), south tall windows, east arched door, west inferred window.
- Iteration 3 (sculptor refinement): Chimney, dark-green fascia bands, concrete step, transom pane divisions.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- NPS Text and Photos PDFs not digitized: both returned 1965-byte 150x90 PNG placeholder 2026-12-17; sculpted from Historic Montana nomination summary + nomination north-elevation photo and historic south/east view viewed via image search
- West elevation openings inferred (unseen)
- Dormer/chimney position from historic B/W view only; exact roof ridge orientation inferred from north hip face
- Interior factory machinery/second floor not modeled
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Principal north carriage facade made legible: proud segmented carriage door, segmental-arch ring + transom, threshold; coursed-rubble bands S/W/E, larger quoins, east arched door. Sparse-evidence label remains. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.
