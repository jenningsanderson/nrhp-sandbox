# 95000536 Cuthbert, D. H., House — sculpting candidate (rebuild from scratch, tranche A)

602 N. Ewing, Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/95000536.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 1016 triangles, 154275 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/95000536.pdf` / `.cache-nrhp-photos/95000536.pdf`
and viewed (contact sheets) where digitized. Text and Photos PDFs digitized; photo pages viewed.
- "two and a half story, Queen Anne style home built of red brick"
- "full two-story octagonal bay on the south"
- "porch which fully spans the front and wraps the southeast corner to the bay"
- "projecting gable dormer/balconet crowns the front facade"
- "oval window set with keystones trims the angled northeast corner"
- "hipped lines over the main block and a gable roof on the rear wing"
- "coursed foundation of native slate"

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000536.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000536.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000536
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `301834de-2657-4572-9031-9a15a055e085`, confidence medium, provisional False.
- Sculpt origin (anchor): lon -112.03236554285715, lat 46.59104094285714
  (models/model-anchors.json, footprint ring vertex-mean,
  verified=True, source cache:overture-montana.json).
- Footprint bbox metres E/N of anchor: x[-10.21, 10.66],
  y[-9.0, 9.82]; ring embedded in `sculpt.py`.
- Footprint mismatch: none recorded in index.

## What improved each round
- Iteration 1 (massing/roof): Hipped main block in rotated street-grid frame, gable rear wing, octagonal south bay, wrap porch, front gable dormer/balconet.
- Iteration 2 (openings/features/materials): Entry+sidelights, paired center upper, oval NE-corner window, bay windows both floors, rear entrance.
- Iteration 3 (sculptor refinement): Pedimented porch entry gable, belt/eave bands, chimney, steps, square window above oval, balustrades.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- Manifest heights 6.48/8.99m are ML means; eave 7.0m/ridge 11.0m from photo proportion + 10ft ceilings in text.
- Porch and south octagonal bay project beyond Overture footprint rectangle; depths inferred from photos. Angled front corners chamfered inside footprint corners.
- Scroll/swag porch ornament, carved spindles, staggered balusters and rusticated lintel detail simplified; chimney position inferred.
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.
