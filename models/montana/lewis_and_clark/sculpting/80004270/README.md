# 80004270 — Cathedral of Saint Helena (rebuild from scratch, tranche B)

Bespoke sculpting script: `sculpt.py` (stages 1 massing / 2 openings+features /
3 refinement). Outputs in this directory: `iteration-1.png`, `iteration-2.png`,
`iteration-3.png` (rendered with `pipeline/render_gltf_png.py`) and
`candidate.gltf` (stage 3). This rebuild does **not** overwrite
`models-by-gers/` or `index.yaml`; promotion is a separate coordinator step.
Old `pipeline/manual/80004270.py` was read as evidence (docstring) only;
no geometry was copied. No generic generator, no photo textures.

## Evidence (county index synthesis/photo record)

- "tawny-colored Bedford Indiana limestone"
- "steeply-pitched red-tile roof"
- "cruciform plan of large Gothic churches"
- "twin transepts"
- "semi-circular apse"
- "Two tiers or stories of tall and relatively-wide windows (at the aisle and clerestory levels)"
- "matched spires are 250 feet tall"
- "collection of life-size statuary on the west front"

NPS: https://npgallery.nps.gov/AssetDetail/NRIS/80004270 ·
Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004270.pdf ·
Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004270.pdf

## Materials / palette

Tawny Bedford limestone (ashlar texture), red-tile steep roofs, stained glass blue accent, dark spires (roof mat on cones). Writer materials are wall (textured) / roof / trim (cream,
fixed) / accent only, so secondary materials are approximated with those
four and labeled here. Heights: eave 20.45 m, total 76.2 m.
Clerestory eave 20.45 (Overture/index), nave ridge 27.5 photo ratio, spire total 76.2=250ft Section 7; 230ft conflict flagged.

## Anchor

GERS `81c86880-c260-408f-b350-f28b7233e6cc`. Sculpt origin = Overture footprint ring vertex-mean,
lon/lat -112.0336073, 46.5901208 (`models/model-anchors.json`),
never the NRHP locator point. Local frame u at -29.4° from east,
v = u + 90°; plan x=east, y=north, glTF [x, height, -y]. Footprint via
`manual_lib.footprint` when its cache is present, else anchor-registry WKB,
re-rooted at the vertex-mean either way.

## Improvement each round

1. **Iteration 1** (`iteration-1.png`): Massing: cruciform nave+aisles, twin west towers, transept block, polygonal apse + side chapels, steep red-tile roofs, octagonal spires.
2. **Iteration 2** (`iteration-2.png`): Openings/features: west rose + three portals, paired lancet belfries, two tiers gothic nave windows, transept great windows + roses, apse lancets.
3. **Iteration 3** (`iteration-3.png`): Refinement: corner pinnacles + crosses, aisle buttresses, statuary niches, rose spokes, transept/apse buttress blocks.

Render viewpoint is the fixed isometric view of `render_gltf_png.py`; facades
facing away are modeled from the same evidence but not visible in the PNGs.
The PNG renderer ignores the wall texture/base colour (walls render beige);
the candidate glTF carries the palette above.

## Gaps / inference

- Spire height conflict 250ft used vs earlier 230ft note; coordinator to confirm.
- Nave ridge/aisle/transept/apse dimensions estimated from photos+footprint.
- Statuary simplified niche figures; tracery mullions/rose spokes; flying buttresses simplified; gargoyles/lucarnes/interior not modeled.
- Unseen elevations inferred from text/photo rhythm where the index record
  is silent; labeled inference, not surveyed detail.
