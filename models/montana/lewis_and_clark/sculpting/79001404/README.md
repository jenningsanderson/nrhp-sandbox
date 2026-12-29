# 79001404 Hauser Mansion — sculpting candidate (rebuild from scratch, tranche A)

720 Madison Ave., Lewis and Clark County. Candidate only —
`models-by-gers/` and `index.yaml` untouched; judge/coordinator promotes.
Agent: daca2d77-0bf2-45e0-8194-379bd69eef83 (subagent session).

## Files
- `sculpt.py` — NEW bespoke script (not copied from `pipeline/manual/79001404.py`;
  old script read only as evidence docstring). Stage parameter:
  `python3 sculpt.py --stage 1|2|3 --out <path>` (1=massing/roof,
  2=+openings/features/materials, 3=+sculptor refinement; default stage 3
  to `candidate.gltf`).
- `iteration-1.png` / `iteration-2.png` / `iteration-3.png` — renders via
  `pipeline/render_gltf_png.py` (small isometric; wall texture not shaded).
- `candidate.gltf` — stage 3, 1204 triangles, 181107 bytes.

## Evidence
Index `materials.evidence` + nomination text/photos fetched sequentially
2026-12-29 to `.cache-nrhp-text/79001404.pdf` / `.cache-nrhp-photos/79001404.pdf`
and viewed (contact sheets) where digitized. Text and Photos PDFs digitized; photo pages viewed.
- "stately two-story red brick structure has a steep gable and hip roof containing an attic"
- "full basement of dressed granite partially raised above grade to allow for basement windows"
- "approximate square footage of the building is 3,000 square feet on each of the two floors"
- "building faces to the east on Madison Avenue. Access is gained by a flight of nine steps leading to the entry porch"
- "square turret on the southeast corner of the building and the porch is set between this turret and the rectangular projection of the front parlor located on the northeast"
- "Another wooden porch is located on the north side of the building alongside the front parlor and terminates in the dining room bay projection"
- "windows are wood double-hung units of 1/1 lights with squared heads"
- "tall windows of the front parlor on the east are in a group of three units. The center unit is wider"
- "windows on the second floor of the front facade are grouped in pairs of two. They have no transom lights but are set in arched openings"
- "group of four windows in the gable above the entry where there are two tall central windows having flanking smaller windows"
- "main entry has two large paneled oak doors with a rectangular stained glass transom"
- "stone window trim, brick mouldings, stained glass, leaded and frosted glass, and a steep wood shingled combination and gable roof"
- "crowned with ornate chimney pots"
- "one-story brick carriage house is loacted behind the house"

## Materials
- Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79001404.pdf
- Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79001404.pdf
- Asset: https://npgallery.nps.gov/AssetDetail/NRIS/79001404
- Model materials: wall texture + roof/trim/accent colors in `sculpt.py`
  constants (writer's 4-material limit; no photo textures).

## Anchor / footprint
- GERS `2edb67ba-7167-49d5-b21a-ebe6c2cd312f`, confidence high, provisional False.
- Sculpt origin (anchor): lon -112.04480313809525, lat 46.595174295238095
  (models/model-anchors.json, footprint ring vertex-mean,
  verified=True, source cache:overture-montana.json).
- Footprint bbox metres E/N of anchor: x[-11.21, 13.66],
  y[-9.8, 9.41]; ring embedded in `sculpt.py`.
- Footprint mismatch: none recorded in index.

## What improved each round
- Iteration 1 (massing/roof): Main hip block, NE parlor gable projection, square SE turret pyramid cap, west wing, entry+north porches, dormers.
- Iteration 2 (openings/features/materials): Paired oak doors, parlor triple + basement triple, paired arched 2nd-floor, gable group of four, dormer windows.
- Iteration 3 (sculptor refinement): Nine-step entry flight (6 modeled), chimney pots/stacks, stone bands, turret arched window, balustrades.
  (Foundation-slab and dormer-placement defects seen in first stage-3
  contact sheet were fixed and all stages re-rendered.)

## Gaps / inference (from index, carried forward)
- Single 1977 photo, bare trees heavily obscure facade/roof; fenestration of south/west/north elevations largely from text + footprint, counts inferred and labeled.
- No Overture height and no dimensions in text; eave 8.4 m / ridge 13.0 m / turret 12.6 m inferred from raised basement + 2 stories + attic and photo proportions.
- Footprint SE corner is chamfered in OSM although text says square turret; turret built square and proud, chamfer not reproduced. West footprint wing treated as rear kitchen/servants wing; separate 1-story carriage house behind not modeled (not in footprint).
- Stained/leaded glass flat accent; ornate chimney pots simplified to capped stacks; porch woodwork/balustrade simplified.
- Heights/colors/opening counts not in evidence are labeled inference in sculpt.py HEIGHT_NOTE/docstring; unseen elevations inferred regular where noted.

## Round 5 improvement (sculptor, not judge — 2026-12-29)

Turret cap eave frame + finial + corner quoins, entry-porch entablature/pediment with thicker columns, main/parlor ridge caps and hip-edge strips for roof-plane separation, granite-basement windows south. `candidate.gltf` is now stage 5; `iteration-5.png` rendered.
