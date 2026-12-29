# 82000593 — Appleton House No. 13 (rebuild from scratch, tranche B)

Bespoke sculpting script: `sculpt.py` (stages 1 massing / 2 openings+features /
3 refinement). Outputs in this directory: `iteration-1.png`, `iteration-2.png`,
`iteration-3.png` (rendered with `pipeline/render_gltf_png.py`) and
`candidate.gltf` (stage 3). This rebuild does **not** overwrite
`models-by-gers/` or `index.yaml`; promotion is a separate coordinator step.
Old `pipeline/manual/82000593.py` was read as evidence (docstring) only;
no geometry was copied. No generic generator, no photo textures.

## Evidence (county index synthesis/photo record)

- "two and one half story Shingle Style residence"
- "principal facades of the house face south and east"
- "foundation is granite and encloses a full basement"
- "southwest corner incorporates a rounded bay with three equally sized windows"
- "Atop this corner turrett is a balcony"
- "Three sided champhered bays project from the east and west walls"
- "square, second story dormer projects from the roof above the front porch"
- "Three gabled dormers project from just below the apex of the roof"
- "engaged front porch is tucked nine feet under the body of the house"
- "Three short brick chimneys"

NPS: https://npgallery.nps.gov/AssetDetail/NRIS/82000593 ·
Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82000593.pdf ·
Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82000593.pdf

## Materials / palette

Staggerbutt wood shingles (clapboard texture, brown-grey), granite foundation/columns (trim), asphalt-shingle sweeping roof, art glass as dark accent. Writer materials are wall (textured) / roof / trim (cream,
fixed) / accent only, so secondary materials are approximated with those
four and labeled here. Heights: eave 7.1 m, total 11.3 m.
Porch eave 4.35/north eave 7.1/ridge 11.3 by stories+photo; Overture 6.02m is neither, flagged.

## Anchor

GERS `4be19ac7-b0fa-476a-8d40-9d6b9a27ad06`. Sculpt origin = Overture footprint ring vertex-mean,
lon/lat -112.0694712, 46.6064619 (`models/model-anchors.json`),
never the NRHP locator point. Local frame u at -21.8° from east,
v = u + 90°; plan x=east, y=north, glTF [x, height, -y]. Footprint via
`manual_lib.footprint` when its cache is present, else anchor-registry WKB,
re-rooted at the vertex-mean either way.

## Improvement each round

1. **Iteration 1** (`iteration-1.png`): Massing: 2.5-story block, SW rounded turret-bay cylinder, east/west chamfered bay prisms, steep gable roof sweeping south over porch.
2. **Iteration 2** (`iteration-2.png`): Openings/features: double doors + transom, porch granite columns, bay windows, square porch dormer, three apex gabled dormers, plate-glass window.
3. **Iteration 3** (`iteration-3.png`): Refinement: turret/dormer balcony rails, beltlines, three brick chimneys (west double-stack), rear porch, balustrades.

Render viewpoint is the fixed isometric view of `render_gltf_png.py`; facades
facing away are modeled from the same evidence but not visible in the PNGs.
The PNG renderer ignores the wall texture/base colour (walls render beige);
the candidate glTF carries the palette above.

## Gaps / inference

- Footprint rectangle has no turret/bays/porches; sculpted proud, flagged.
- Art-glass transoms and curved east-bay wall simplified to flat accent/balustrade.
- North/rear fenestration partly inferred.
- Unseen elevations inferred from text/photo rhythm where the index record
  is silent; labeled inference, not surveyed detail.

## Round 5 (fix loop, stage 5)

Applied JUDGE held reasons non-additively (stage 5 in `sculpt.py`,
`iteration-5.png`, `candidate.gltf` = stage 5; stages 1–4 preserved,
stage-4 additions suppressed at stage 5 so nothing is duplicated):
sweeping south roof re-pitched to meet the main eave at the 2nd/3rd
beltline (7.35 m, was 8.6 m burying dormers); three gabled dormers
re-placed just below the apex with sills at the main-roof surface and
cheeks running upslope to near the ridge, tall windows fully proud;
square porch dormer re-placed flush/proud through the sweeping slope
with its balcony atop it; chimneys replaced with three short brick
stacks (west double-stack straddling the ridge, two singles, tops
~0.25 m over local roof) with thin cylindrical metal extensions, per
"three short brick chimneys with cylindrical metal extensions".
Main-roof slopes are triangulated in strips (same planes) so painter
renders sort dormers against the roof locally. Same-agent fix loop;
independent re-judge pending — no pass claimed here.
