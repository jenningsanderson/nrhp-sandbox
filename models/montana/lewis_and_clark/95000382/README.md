---
nrhp_ref: '95000382'
name: Stearns Hall
state: montana
county: Lewis and Clark
city: Wolf Creek
address: 2 mi. N of jct. of MT 200 and Hwy. 434
gers_id: 69134957-3429-43f3-a42c-2f32e69a35c0
status: finished
publishable: true
held_reason: null
lon: -112.27656578000001
lat: 47.20769228
eave_height_m: 2.66
total_height_m: 7.19
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000382.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000382.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000382
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.27656578000001
  lat: 47.20769228
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000500000091ed7c3fb5115cc001851f41969a4740aa91a7f6b3115cc0c1e9b875929a47407c4a2943b0115cc0a2821ec5949a474064a6fe8bb1115cc0e21d8590989a474091ed7c3fb5115cc001851f41969a4740
  bbox:
  - -112.2766875
  - 47.2075946
  - -112.2763832
  - 47.2077809
  index_anchor_offset_m: 2.35
---

# 95000382 — Stearns Hall (rebuild from scratch, tranche B)

Bespoke sculpting script: `sculpt.py` (stages 1 massing / 2 openings+features /
3 refinement). Outputs in this directory: `iteration-1.png`, `iteration-2.png`,
`iteration-3.png` (rendered with `pipeline/render_gltf_png.py`) and
`candidate.gltf` (stage 3). This rebuild does **not** overwrite
`models-by-gers/` or `index.yaml`; promotion is a separate coordinator step.
Old `pipeline/manual/95000382.py` was read as evidence (docstring) only;
no geometry was copied. No generic generator, no photo textures.

## Evidence (county index synthesis/photo record)

- "one and a half story balloon-framed barn form building"
- "east-west orientation with the main facade facing east"
- "rectangular massing and gambrel roof"
- "eaves have a box cornice and the roof is finished with cut wooden shingles"
- "entire exterior of the building is covered with narrow lap siding"
- "central entrance with a wooden panel door and two window openings placed symmetrically above it"
- "south elevation originally had three window placements with high fixed 3-pane units but today only two are visible"
- "Along the north side, a one-story shed roof addition was added that runs the length of the building"
- "Two original chimneys still project above the roofline"

NPS: https://npgallery.nps.gov/AssetDetail/NRIS/95000382 ·
Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000382.pdf ·
Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000382.pdf

## Materials / palette

Narrow lap siding (clapboard texture, weathered), cut wood-shingle gambrel roof, stone/concrete foundation, boarded windows dark accent. Writer materials are wall (textured) / roof / trim (cream,
fixed) / accent only, so secondary materials are approximated with those
four and labeled here. Heights: eave 3.4 m, total 7.19 m.
Eave 3.4/gambrel ridge 7.19 (index); chimney tops exceed ridge, noted.

## Anchor

GERS `69134957-3429-43f3-a42c-2f32e69a35c0`. Sculpt origin = Overture footprint ring vertex-mean,
lon/lat -112.2765658, 47.2076923 (`county index.yaml anchor`),
never the NRHP locator point. Local frame u at 24.5° from east,
v = u + 90°; plan x=east, y=north, glTF [x, height, -y]. Footprint via
`manual_lib.footprint` when its cache is present, else anchor-registry WKB,
re-rooted at the vertex-mean either way.

## Improvement each round

1. **Iteration 1** (`iteration-1.png`): Massing: rectangular barn block + full-length north shed addition, two-stage gambrel roof, foundation/water-table band.
2. **Iteration 2** (`iteration-2.png`): Openings/features: east central door + two symmetric upper windows, south high windows, north addition tall windows + NW entrance, west door/window.
3. **Iteration 3** (`iteration-3.png`): Refinement: box cornice, two chimneys + stovepipe, boarded third south window panel, cement stoop/pad.

Render viewpoint is the fixed isometric view of `render_gltf_png.py`; facades
facing away are modeled from the same evidence but not visible in the PNGs.
The PNG renderer ignores the wall texture/base colour (walls render beige);
the candidate glTF carries the palette above.

## Gaps / inference

- Outhouse west separate contributing structure, not modeled.
- Boarded windows dark accent; deterioration/shingle loss not modeled.
- Main/addition width split interpreted within footprint.
- Distant photo unusable; facade from text.
- Unseen elevations inferred from text/photo rhythm where the index record
  is silent; labeled inference, not surveyed detail.

## Judge reviews

# JUDGE — 95000382 Stearns Hall (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 2.5/3/3/3.5/4.5 = 3.30
- Largest fix (stage 4): Gambrel-break flashing + ridge cap to make two-stage gambrel legible, east boarded pair/door and 3 high south windows enlarged/proud (stage 4). Blind massing 2.5 revised: gambrel was coded but break was illegible in painter render.
- Final scores: 3.5/3.5/3/3.5/4.5 = 3.60
- Verdict: **PASS**
- Footprint: IoU 0.92, coverage 1.00, over 25 m2 (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: 1.5-story gambrel barn, lap siding, north shed addition full length, east central door + symmetric upper boarded windows, 2 chimneys + stovepipe match text; photo distant/unusable.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/95000382 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000382.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000382.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
