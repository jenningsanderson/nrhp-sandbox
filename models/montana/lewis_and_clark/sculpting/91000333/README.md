# 91000333 Olsen House — sculpting candidate (rebuild from scratch, tranche A)

516 N. Park, Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/91000333.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 1132 triangles, 169540 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/91000333.pdf` / `.cache-nrhp-photos/91000333.pdf`
and viewed (contact sheets) where digitized. Text and Photos PDFs digitized; photo pages viewed.
- "front (east), two-story section, is of Italianate styling"
- "low-pitched, hip roof"
- "deep, single bracketed eaves"
- "full-width, covered porch"
- "Tuscan order columns in groupings of two and three resting upon stone piers"
- "oval, decorative, fixed-pane window"
- "short, Palladian type dormer window projecting from the east side of the roof"
- "uncoursed (or "broken-face") ashlar"
- "one-story laundry room was built to the west (rear) end"

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000333.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000333.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000333
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `47ba322d-a181-4887-b4e3-c09b0ec0b99a`, confidence medium, provisional False.
- Sculpt origin (anchor): lon -112.04059304545454, lat 46.59245614545455
  (models/model-anchors.json, footprint ring vertex-mean,
  verified=True, source cache:overture-montana.json).
- Footprint bbox metres E/N of anchor: x[-9.71, 6.2],
  y[-5.92, 4.69]; ring embedded in `sculpt.py`.
- Footprint mismatch: none recorded in index.

## What improved each round
- Iteration 1 (massing/roof): Front Italianate hip block, rear gabled stone wing, full-width east porch, west laundry, Palladian dormer.
- Iteration 2 (openings/features/materials): Offset entry, cottage window, paired upper + oval between, rear arched 2-over-2 rows N/S, attic window.
- Iteration 3 (sculptor refinement): Bracketed-eave bands, porch pediment, N/S ashlar chimneys, laundry deck, steps, balustrade.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- Manifest eave 5.85m is an ML mean height, too low for two stories + porch roof; eave 6.8m by photo proportion, ridge 9.58m kept from manifest total. Rear wing eave/ridge estimated from photos.
- East porch and west laundry/deck project beyond Overture footprint (footprint is main T massing); porch depth and laundry depth inferred from photos.
- Oval window rendered circular; diamond dormer lights, brackets, lattice and balustrade simplified; interior/landscape/signage not modeled.
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.
