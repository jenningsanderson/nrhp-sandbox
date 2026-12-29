# 12001086 Huseby, John H,. House — sculpting candidate (rebuild from scratch, tranche A)

511 E. 6th Ave., Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/12001086.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 604 triangles, 94808 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/12001086.pdf` / `.cache-nrhp-photos/12001086.pdf`
and viewed (contact sheets) where digitized. TEXT-ONLY: Photos PDF returned 1,924-byte PNG placeholder; no photo viewpoint/colors.
- "two-story brick bearing construction with a stone basement"
- "porch supporting a second story balcony"
- "West of the entry is a 13-light fixed window"
- "three-sided bay which extends from the stone basement to the top of the second story"
- "roof a modified saltbox, appearance of Mansard from front"
- "front of the house is faced with copper shingles"
- "original wood brackets and cornices"
- "rowlock brick segmentally arched tops"
- "only two small one-over-one double hung windows occur in the west elevation"
- "solid brick except for one small one-over-one double-hung window in the middle of the second story"
- "sun room added across the back, south wall"

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12001086.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12001086.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/12001086
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `38493b23-4cbe-466b-b57f-6ff81ed6bbc6`, confidence medium, provisional False.
- Sculpt origin (anchor): lon -112.03160685714286, lat 46.58646685714286
  (models/model-anchors.json, footprint ring vertex-mean,
  verified=True, source conflation/montana-review-queue.json).
- Footprint bbox metres E/N of anchor: x[-5.29, 8.86],
  y[-4.52, 8.31]; ring embedded in `sculpt.py`.
- Footprint mismatch: Moderate: OSM L polygon 14.15x12.82m; main block sculpted x[-4.45,6.79] y[-3.67,6.16] (11.24x9.83m, depth ~= text 30-ft roof) + south sunroom strip. NW sliver x[-7.36,-4.45] treated as merged neighbouring house (text: 12 ft away) and left empty; interpretation needs GIS review. ML height 3.72m set aside.

## What improved each round
- Iteration 1 (massing/roof): Main brick block with bespoke modified-saltbox roof (steep copper front/shallow rear), 3-sided east bay, NW porch, south sunroom; NW neighbour sliver left empty.
- Iteration 2 (openings/features/materials): Entry, 13-light fixed, balcony door, bay arched/paired, sparse west/east windows per text, sunroom glazing.
- Iteration 3 (sculptor refinement): Balcony slab, cornice band, flush E/W chimneys, steps, balustrade.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- TEXT-ONLY: Photos PDF fetched 2026-12-17 returned a 1924-byte PNG 'Not Authorized' placeholder, not a digitized photos PDF; no photo viewpoint or colors. Brick/copper colors conventional, labeled inference.
- Heights inferred from two stories + saltbox text; ML/Overture height 3.72m rejected as incompatible.
- Porch/bay exact dimensions, bracket spacing, sunroom fenestration inferred from text proportions; 2001 east garage excluded as later addition.
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Principal north facade strengthened: porch columns, balcony entablature/balusters/rail, three-sided bay glazing (lower+upper+angled faces) with mullions/belt band, 13-light fixed-window grid, larger brackets, copper-shingle course lines on the steep saltbox front. Text-only label and NW-sliver footprint interpretation remain held/documented. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.
