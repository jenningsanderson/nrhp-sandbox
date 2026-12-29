# 92000114 Silver King Ranch — sculpting candidate (rebuild from scratch, tranche A)

Roughly 15 mi. NE of Lincoln in Helena NF, Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/92000114.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 692 triangles, 107482 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/92000114.pdf` / `.cache-nrhp-photos/92000114.pdf`
and viewed (contact sheets) where digitized. Text and Photos PDFs digitized; photo pages viewed.
- "Measuring 61'9" long x 31'8" wide, this two story log building is constructed of peeled, square-notched logs, trimmed with cornerboards"
- "It is square in massing with a projecting rear wing, and a steeply-pitched hipped roof capped by a small gable"
- "A central chimney rises above the roof's gable peak"
- "On the east elevation, an open shed porch supported on log posts spans the first story"
- "Two doors enter from this side, and are set to either end of the wall. Between them, a pair of windows, double-hung, 1-over-1 is set just off center"
- "Above this a shed-roofed balcony originally projected, this was later enclosed as a small sitting room"
- "On the west elevation, a single story gabled wing projects"
- "Fifteen contributing historic buildings, sites and structures comprise this complex"

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000114.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000114.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000114
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `344f360a-190b-407f-a11d-aeb76b97be41`, confidence low, provisional True.
- Sculpt origin (anchor): lon -112.56109408, lat 47.07184976
  (models/model-anchors.json, footprint ring vertex-mean,
  verified=False, source conflation/montana-review-queue.json).
- Footprint bbox metres E/N of anchor: x[-6.18, 7.35],
  y[-8.36, 5.58]; ring embedded in `sculpt.py`.
- Footprint mismatch: Major/partial: ML footprint ~11.1 x 10.3 m covers main block + porch only; text total length 61'9" (18.8 m) incl. rear west wing, which is sculpted westward beyond the footprint. Other 14 contributing buildings not in footprint/not modeled. Provisional low-confidence match.

## What improved each round
- Iteration 1 (massing/roof): Log main block steep hip + small gable cap, east shed porch, enclosed balcony block, west gabled wing beyond footprint per text length.
- Iteration 2 (openings/features/materials): Two east doors, off-center window pair, balcony window, 2-over-2 side rows, wing windows/door.
- Iteration 3 (sculptor refinement): Central chimney above cap, cornerboards, porch band/steps/balustrade.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- Only the Owen Byrnes Residence modeled; other 14 contributing ranch resources (barn, bunkhouse, loafing shed, outbuildings, sites) not modeled
- Match provisional/low confidence; footprint identification as residence main block is interpretation of size/photo synthesis
- No text heights; eave 5.7 m / cap 8.9 m / chimney 9.5 m by photo proportion, ML height 3.80 m rejected
- Log notching/chinking detail represented by horizontal course texture + cornerboards only
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

SKIPPED (footprint-held, document only): footprintFit 2.0, provisional low-confidence match, west wing beyond footprint, 14 other contributing resources omitted. No sculpt.py/candidate/render change in round 5; needs rematch/GIS + complex-scope decision before any further sculpting.
