---
nrhp_ref: '14000080'
name: Haight-Bridgwater House
state: montana
county: Lewis and Clark
city: Helena
address: 502 Peosta
gers_id: 8f990fb3-1e94-41f3-8054-5dd0283e3ccc
status: finished
publishable: true
held_reason: null
lon: -112.0415897142857
lat: 46.60249761428572
eave_height_m: 4.41
total_height_m: 5.55
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000080.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000080.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000080
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.0415897142857
  lat: 46.60249761428572
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 01030000000100000007000000aa46af06a8025cc0904b1c79204d474026be7f98a9025cc0d14e1773214d4740736c98fcaa025cc03e2b1f381d4d4740d97c5c1baa025cc0273108ac1c4d47400ed8d5e4a9025cc0b09e49511d4d4740f7afac34a9025cc0869565e31c4d4740aa46af06a8025cc0904b1c79204d4740
  bbox:
  - -112.0416862
  - 46.6024375
  - -112.0415055
  - 46.6025833
  index_anchor_offset_m: 0.95
---

# 14000080 — Haight-Bridgwater House (rebuild from scratch, tranche B)

Bespoke sculpting script: `sculpt.py` (stages 1 massing / 2 openings+features /
3 refinement). Outputs in this directory: `iteration-1.png`, `iteration-2.png`,
`iteration-3.png` (rendered with `pipeline/render_gltf_png.py`) and
`candidate.gltf` (stage 3). This rebuild does **not** overwrite
`models-by-gers/` or `index.yaml`; promotion is a separate coordinator step.
Old `pipeline/manual/14000080.py` was read as evidence (docstring) only;
no geometry was copied. No generic generator, no photo textures.

## Evidence (county index synthesis/photo record)

- "Measuring twenty-four feet wide and forty-two feet deep"
- "Wood clapboard covers the exterior walls"
- "asphalt-shingle hipped roof, topped with a gabled peak"
- "gable-roofed kitchen extension constitutes the north side"
- "eight-and-one-half foot wide by six-foot deep enclosed entry off-center to the west"
- "narrow hipped back porch fills the ell at the north end of the east elevation"
- "porch features wood-shingled half-walls below ribbons of one-over-one wood-frame fixed windows"
- "roof displays boxed eaves with wood trim boards"
- "single metal stovepipe protrudes from high on the south side of the kitchen extension's west slope"

NPS: https://npgallery.nps.gov/AssetDetail/NRIS/14000080 ·
Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000080.pdf ·
Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000080.pdf

## Materials / palette

Pale wood clapboard (colour inferred, no photo), asphalt-shingle hip+gabled peak, concrete foundation band, shingled porch half-walls. Writer materials are wall (textured) / roof / trim (cream,
fixed) / accent only, so secondary materials are approximated with those
four and labeled here. Heights: eave 3.15 m, total 5.55 m.
Eave 3.15/gabled peak 5.55 one-story form; Overture ML 4.41m not used as eave, flagged.

## Anchor

GERS `8f990fb3-1e94-41f3-8054-5dd0283e3ccc`. Sculpt origin = Overture footprint ring vertex-mean,
lon/lat -112.0415897, 46.6024976 (`county index.yaml anchor`),
never the NRHP locator point. Local frame u at 65.5° from east,
v = u + 90°; plan x=east, y=north, glTF [x, height, -y]. Footprint via
`manual_lib.footprint` when its cache is present, else anchor-registry WKB,
re-rooted at the vertex-mean either way.

## Improvement each round

1. **Iteration 1** (`iteration-1.png`): Massing: 7.32x12.80m evidence rectangle along footprint axes, hipped roof topped with gabled peak, north kitchen extension.
2. **Iteration 2** (`iteration-2.png`): Openings/features: enclosed south entry off-center west, east back-porch ell with ribbon windows, 1/1 windows each elevation, kitchen/vent windows.
3. **Iteration 3** (`iteration-3.png`): Refinement: boxed-eave band, window shingle awnings, stovepipe, porch steps/door, foundation band.

Render viewpoint is the fixed isometric view of `render_gltf_png.py`; facades
facing away are modeled from the same evidence but not visible in the PNGs.
The PNG renderer ignores the wall texture/base colour (walls render beige);
the candidate glTF carries the palette above.

## Gaps / inference

- TEXT-ONLY, no photo; colour inferred pale clapboard.
- Footprint merges house+garage/yard; evidence 24x42ft form along footprint axes.
- Contributing garage north omitted from single-building model.
- Exact hip/gable-peak junction interpreted from text.
- Unseen elevations inferred from text/photo rhythm where the index record
  is silent; labeled inference, not surveyed detail.

## Judge reviews

# JUDGE — 14000080 Haight-Bridgwater House (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 3.5/3.5/3/4/3 = 3.40
- Largest fix (stage 4): Enclosed-entry door/side pair and back-porch ribbon windows proud, SE tall 1/1, half-wall cap (stage 4).
- Final scores: 3.5/4/3.5/4/3 = 3.60
- Verdict: **PASS**
- Footprint: IoU 0.74, coverage 0.94, over 31 m2 (footprint merges house+garage/yard) (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: TEXT-ONLY (photos not digitized): 24x42 ft clapboard, hipped roof w/ gabled peak, north gable kitchen extension, shed entry, hipped back porch, stovepipe per text; colour inferred.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/14000080 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000080.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000080.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
