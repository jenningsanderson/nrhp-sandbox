---
nrhp_ref: 07000591
name: Pope, Francis and Hannah, House
state: montana
county: Lewis and Clark
city: Helena
address: 327 N. Rodney
gers_id: 7d5dab0b-326a-4594-986f-fa0395f36867
status: finished
publishable: true
held_reason: null
lon: -112.03272324782608
lat: 46.58768132608695
eave_height_m: 5.23
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000591.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000591.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000591
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.03272324782608
  lat: 46.58768132608695
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000017000000f340bf4a19025cc029c8748d3b4b4740224f92ae19025cc058a835cd3b4b474052fea4901a025cc01ede7360394b47408e4aa07719025cc084054191384b4740f9a1d28819025cc048ed8f41384b4740ff33942419025cc0016fdcbd374b4740ac1e300f19025cc02b926577374b4740354af2b718025cc0de6ae745374b4740472bad7518025cc0c0232a54374b47407d410b0918025cc03d450e11374b474071f211e717025cc0d260095a374b474071c79bfc16025cc0fcf95ba7364b47407d19315816025cc0ba049612384b47406c38769a16025cc0bf65a950384b474000b3316516025cc0b3e501d1384b47402444f98216025cc04ed8d9eb384b4740952ded2f16025cc02a7288b8394b4740fa4e82ed16025cc006b0123d3a4b474036f405e316025cc000d9356b3a4b47407d13f9e417025cc03b7b1d273b4b474059de550f18025cc05361c7da3a4b47405e6adf3719025cc0caed4dc23b4b4740f340bf4a19025cc029c8748d3b4b4740
  bbox:
  - -112.0328714
  - 46.5876054
  - -112.0326042
  - 46.5877625
  index_anchor_offset_m: 0.94
---

# 07000591 — Pope, Francis and Hannah, House (rebuild from scratch, tranche B)

Bespoke sculpting script: `sculpt.py` (stages 1 massing / 2 openings+features /
3 refinement). Outputs in this directory: `iteration-1.png`, `iteration-2.png`,
`iteration-3.png` (rendered with `pipeline/render_gltf_png.py`) and
`candidate.gltf` (stage 3). This rebuild does **not** overwrite
`models-by-gers/` or `index.yaml`; promotion is a separate coordinator step.
Old `pipeline/manual/07000591.py` was read as evidence (docstring) only;
no geometry was copied. No generic generator, no photo textures.

## Evidence (county index synthesis/photo record)

- "multi-gabled, steeply pitched roof with multiple dormers of varied sizes and shapes typical of the Queen Anne style"
- "rests upon a rubblestone foundation and the windows have granite sills"
- "home is of painted brick and has a cedar shake roof with slight overhanging eaves"
- "A belt course separates the first and second stories. The cornice is a simple, wide band."
- "There are also Eastlake details."

NPS: https://npgallery.nps.gov/AssetDetail/NRIS/07000591 ·
Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000591.pdf ·
Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000591.pdf

## Materials / palette

Painted brick (brick texture, warm cream inferred), cedar shake roof, rubblestone foundation band, granite sills (trim). Writer materials are wall (textured) / roof / trim (cream,
fixed) / accent only, so secondary materials are approximated with those
four and labeled here. Heights: eave 5.9 m, total 9.0 m.
Eave 5.9/ridge 9.0 inferred 2-story steep roof; Overture ML 5.23m below plausible eave, flagged. Chimney caps ~10.5.

## Anchor

GERS `7d5dab0b-326a-4594-986f-fa0395f36867`. Sculpt origin = Overture footprint ring vertex-mean,
lon/lat -112.0327232, 46.5876813 (`county index.yaml anchor`),
never the NRHP locator point. Local frame u at -28° from east,
v = u + 90°; plan x=east, y=north, glTF [x, height, -y]. Footprint via
`manual_lib.footprint` when its cache is present, else anchor-registry WKB,
re-rooted at the vertex-mean either way.

## Improvement each round

1. **Iteration 1** (`iteration-1.png`): Massing: footprint-following main block, west block, angled SW bay prism, SE wing, multi-gabled steep roofs.
2. **Iteration 2** (`iteration-2.png`): Openings/features: inferred Queen Anne window rhythm all faces, NE entry + steps, varied dormers (gable/hip/shed forms).
3. **Iteration 3** (`iteration-3.png`): Refinement: belt course + wide cornice bands, foundation band, chimneys, bay hip cap, porch columns.

Render viewpoint is the fixed isometric view of `render_gltf_png.py`; facades
facing away are modeled from the same evidence but not visible in the PNGs.
The PNG renderer ignores the wall texture/base colour (walls render beige);
the candidate glTF carries the palette above.

## Gaps / inference

- TEXT-ONLY, no photo: fenestration, entry position, dormer shapes, chimneys, paint colour inferred and labeled.
- Eastlake detail unspecified in text; only belt/cornice bands modeled.
- Contributing second building not in footprint, excluded.
- Unseen elevations inferred from text/photo rhythm where the index record
  is silent; labeled inference, not surveyed detail.

## Judge reviews

# JUDGE — 07000591 Pope, Francis and Hannah, House (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 3.5/3/3/3/4 = 3.30
- Largest fix (stage 4): Four varied dormers proud on south/north slopes + fuller window rhythm (stage 4).
- Final scores: 3.5/3.5/3.5/3/4 = 3.50
- Verdict: **PASS**
- Footprint: IoU 0.83, coverage 0.99, over 41 m2 (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: TEXT-ONLY (nomination photos not digitized): multi-gabled steep Queen Anne, painted brick (cream inferred), cedar shake, belt course/cornice, rubblestone foundation per text; fenestration/dormers inferred, labeled.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/07000591 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000591.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000591.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
