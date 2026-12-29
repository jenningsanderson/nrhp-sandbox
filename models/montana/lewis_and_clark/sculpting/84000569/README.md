# 84000569 Young Women's Christian Association (Independent) — sculpting candidate (rebuild from scratch, tranche A)

501 N. Park St., Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/84000569.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 1338 triangles, 200906 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/84000569.pdf` / `.cache-nrhp-photos/84000569.pdf`
and viewed (contact sheets) where digitized. Text and Photos PDFs digitized; photo pages viewed.
- "two and one-half story Helena Y.W.C.A. building"
- "daylight basement reads as a full story at the east (rear) end"
- "wide, collonaded loggia/terrace is inset on the south facade"
- "entry portico on Park St. is rectilinear in design and features brick-faced wooden columns which support a second floor balcony"
- "A similar porch and balcony is attached to the east end"
- "simulated quoining fashioned in brick at the corners"
- "soldier course that wraps around the building between the basement and first floor levels"
- "brick belt course at the sill level of the second floor windows"
- "windows are predominately 4/1 double hung sash"
- "gently pitched hipped roof is finished with decorative modillions"
- "textured, earth tone bricks"

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000569.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000569.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000569
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `37076085-eeb6-4f11-8d90-5eb3a19aa74d`, confidence medium, provisional True.
- Sculpt origin (anchor): lon -112.03974592941177, lat 46.592187476470585
  (models/model-anchors.json, footprint ring vertex-mean,
  verified=True, source conflation/montana-review-queue.json).
- Footprint bbox metres E/N of anchor: x[-23.12, 15.46],
  y[-8.12, 8.15]; ring embedded in `sculpt.py`.
- Footprint mismatch: none recorded in index.

## What improved each round
- Iteration 1 (massing/roof): Long brick block gentle hip, east porch mass, south loggia terrace, west portico, south+west shed dormers.
- Iteration 2 (openings/features/materials): 4/1 sash three rows south + inferred north, west entry, loggia French doors, dormer windows.
- Iteration 3 (sculptor refinement): Soldier + belt + modillion bands, corner quoining, YWCA sign band (no lettering), balcony slab, chimney, steps.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- North fenestration/dormer inferred regular; no north photo in PDF.
- Heights: eave 9.0m/ridge 12.1m from daylight-basement+2 floors and photo proportion; Overture height 8.2m, manifest total 11.4m.
- YWCA sign lettering not modeled (accent band only); sloping grade flattened to basement datum, west steps taller than in photo p.1.
- Footprint 16-gon followed for main walls incl. loggia inset/east porch; dormer/chimney positions from photos pp.1,3,5 approximate.
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

South loggia recessed dark back wall with thicker columns, entablature, balusters and end piers; west portico entablature/pediment and square brick piers; south/west shed-dormer glazing grids with caps; east porch columns/balcony slab — massing separation against the slab read. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.
