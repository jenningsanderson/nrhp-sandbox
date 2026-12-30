---
nrhp_ref: '80004270'
name: Cathedral of Saint Helena
state: montana
county: Lewis and Clark
city: Helena
address: 530 N. Ewing St.
gers_id: 81c86880-c260-408f-b350-f28b7233e6cc
status: finished
publishable: true
held_reason: null
lon: -112.033607292
lat: 46.590120832000004
eave_height_m: 20.45
total_height_m: 76.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004270.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004270.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80004270
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.033607292
  lat: 46.590120832000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000001900000044a9184229025cc03fcf55a98f4b47409c5e73582b025cc06848cb37914b47400785f70b2c025cc0222c746f8f4b47405405fe4b2d025cc0eeae58688c4b4740602349102e025cc0485cb68c8a4b4740e93d3a1a2c025cc0ef5ea406894b4740b44181d22b025cc0fb7cefca894b474098dbbddc27025cc026080db3864b474015562aa828025cc0e0bda3c6844b4740ec7df49727025cc0f2e615f4834b47402283818c25025cc011340b59824b4740a664390925025cc0c320faff824b47402fc1a90f24025cc09a8ddf25824b4740a137706223025cc0765bd889814b4740712c393822025cc004dc3d8a844b474036b5c76622025cc0217f1fc4844b47407e7ece9321025cc056e8cdf2864b4740ef67c24021025cc0c1ccd2a9864b4740c64a71fa1f025cc05a8528ba894b474096a9937d21025cc0adf314de8a4b47401871a6ae21025cc06b4606b98b4b474094cb35bb24025cc0f9e010058e4b4740642df47725025cc0f485353a8c4b474038b6436829025cc0f87eb4498f4b474044a9184229025cc03fcf55a98f4b4740
  bbox:
  - -112.0340615
  - 46.5898907
  - -112.0332018
  - 46.5903692
  index_anchor_offset_m: 4.39
---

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
lon/lat -112.0336073, 46.5901208 (`county index.yaml anchor`),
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

## Judge reviews

# JUDGE — 80004270 Cathedral of Saint Helena (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 4.5/3/4/4.5/4.5 = 4.10
- Largest fix (stage 4): Two-tier aisle/clerestory gothic windows enlarged/proud (5 bays), tower flank lancets, west gablet (stage 4).
- Final scores: 4.5/3.5/4/4.5/4.5 = 4.20
- Verdict: **PASS**
- Footprint: IoU 0.93, coverage 0.97, over 64 m2 (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: Tawny limestone, red-tile steep roofs, cruciform plan, twin 250 ft spires, apse/transepts/chapels, rose/portals match text/photo; statuary simplified niches.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/80004270 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80004270.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80004270.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
