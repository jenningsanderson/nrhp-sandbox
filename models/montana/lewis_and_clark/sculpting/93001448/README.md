# 93001448 House of the Good Shepherd Historic District — sculpting candidate (rebuild from scratch, tranche A)

Area surrounding jct. of 9th Ave. and N. Hoback St., Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/93001448.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 1098 triangles, 166118 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/93001448.pdf` / `.cache-nrhp-photos/93001448.pdf`
and viewed (contact sheets) where digitized. Text and Photos PDFs digitized; photo pages viewed.
- "convent... 1 1/2-story brick residence with Second Empire influences, rectangular massing with projecting bays, open porches wrap the corners on the main facade"
- "first story composed of brick, brick-relieving arches, rosettes above window heads, plain stone sills, field stone foundation"
- "second story windows interrupt a mansard roof line, now capped with a hipped roof with adorned projecting eaves"
- "east elevation dominated by a one-story square bay, pair of double-hung windows on the east with a single window in each side; side porch at southeast corner balances main entry porch on northeast"
- "porch features free-standing and engaged turned columns with squared posts; front entry door paneled with glazing bordered with small paned multi-colored glass"
- "west rear porch expanded, flat single-story brick addition, clapboard porch, windows double-hung 1-over-1 main, 2-over-2 and 6-over-1 upper"

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001448.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001448.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001448
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `2272e46d-b8dc-4efd-9ae8-ed2338888052`, confidence high, provisional False.
- Sculpt origin (anchor): lon -112.026056, lat 46.587530599999994
  (models/model-anchors.json, footprint ring vertex-mean,
  verified=False, source cache:overture-montana.json).
- Footprint bbox metres E/N of anchor: x[-5.05, 3.37],
  y[-9.02, 6.01]; ring embedded in `sculpt.py`.
- Footprint mismatch: none recorded in index.

## What improved each round
- Iteration 1 (massing/roof): Brick convent block, two-stage mansard + hipped cap, east square bay, NE/SE corner porches, west rear addition.
- Iteration 2 (openings/features/materials): Arched relieving-arch windows, bay pair+side singles, mansard-slope windows, paneled entry.
- Iteration 3 (sculptor refinement): Rosette discs above heads, cornice band, porch steps/balustrades, chimney.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- District has 4 primary buildings; matched footprint is the Convent only. Chapel (adjoined NW), dormitory, church are separate footprints not modeled here - coordinator may need additional GERS matches for district completeness.
- Convent identification inferred: east long facade Photos p.3 (caption p.4) central square bay + corner wrap porches + mansard/hipped cap matches Section 7 convent; church/chapel long axes E-W, dormitory irregular.
- Mansard windows modeled flush on slope base; exact dormer cheek geometry not in photos. West rear addition/porch extent approximate (no west photo zoomed).
- Heights above Overture eave by photo ratio.
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Dormers now interrupt the east mansard slope at the mansard-window positions, rosettes/relieving arches enlarged in accent, field-stone foundation band on E/N/S, porch columns/entablatures and east-bay cap frame strengthened so mansard vs hipped cap separate. District incompleteness (convent only) and unverified anchor cannot be fixed inside this footprint and remain held. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.
