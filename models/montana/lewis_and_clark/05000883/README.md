---
nrhp_ref: 05000883
name: Gilpatrick--Root House
state: montana
county: Lewis and Clark
city: Helena
address: 604 Dearborn Ave.
gers_id: 801b8780-26bf-4451-88e1-3887dd6d0ac0
status: finished
publishable: true
held_reason: null
lon: -112.0431053111111
lat: 46.59305492222222
eave_height_m: 4.93
total_height_m: 7.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000883.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000883.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000883
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.0431053111111
  lat: 46.59305492222222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 0103000000010000000900000056ad9685c0025cc0232015b5ea4b4740a197f672c4025cc0b2acea9bea4b47408439306fc4025cc0a0ff7975e94b47401381ea1fc4025cc0ca7e2777e94b4740a224c918c4025cc07e01bd70e74b47404ad1cabdc0025cc007b7b585e74b47409dcf25c1c0025cc000f4458ce84b47401bf1097ec0025cc02a73f38de84b474056ad9685c0025cc0232015b5ea4b4740
  bbox:
  - -112.0432403
  - 46.5930005
  - -112.0429988
  - 46.5931002
  index_anchor_offset_m: 0.8
---

# 05000883 — Gilpatrick--Root House (rebuild from scratch, tranche B)

Bespoke sculpting script: `sculpt.py` (stages 1 massing / 2 openings+features /
3 refinement). Outputs in this directory: `iteration-1.png`, `iteration-2.png`,
`iteration-3.png` (rendered with `pipeline/render_gltf_png.py`) and
`candidate.gltf` (stage 3). This rebuild does **not** overwrite
`models-by-gers/` or `index.yaml`; promotion is a separate coordinator step.
Old `pipeline/manual/05000883.py` was read as evidence (docstring) only;
no geometry was copied. No generic generator, no photo textures.

## Evidence (county index synthesis/photo record)

- "one and one-half story brick building on a rubble stone foundation"
- "front gable portion to the north, and a side-gabled south bay"
- "single story shed-roofed porch within the ell shelters the entrance"
- "kitchen bay, located at the west (rear) side of the house ... boasts a hipped roofline"
- "wide, boxed eaves add drama to the building"
- "ribbon of three double-hung windows ... grace the first story of the north bay"
- "diamond-light sidelights flank the paneled wood entry door"
- "gabled dormer protrudes from the roof slope"

NPS: https://npgallery.nps.gov/AssetDetail/NRIS/05000883 ·
Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000883.pdf ·
Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000883.pdf

## Materials / palette

Stuccoed brick cream (plain), dark steep shingle roofs, rubble stone foundation band, diamond-light sash as accent with cross muntins. Writer materials are wall (textured) / roof / trim (cream,
fixed) / accent only, so secondary materials are approximated with those
four and labeled here. Heights: eave 3.55 m, total 7.36 m.
Eave 3.55 photo proportion/ridge 7.36; Overture ML 4.93m between, flagged. Chimney to ~7.9.

## Anchor

GERS `801b8780-26bf-4451-88e1-3887dd6d0ac0`. Sculpt origin = Overture footprint ring vertex-mean,
lon/lat -112.0431053, 46.5930549 (`county index.yaml anchor`),
never the NRHP locator point. Local frame u at 1° from east,
v = u + 90°; plan x=east, y=north, glTF [x, height, -y]. Footprint via
`manual_lib.footprint` when its cache is present, else anchor-registry WKB,
re-rooted at the vertex-mean either way.

## Improvement each round

1. **Iteration 1** (`iteration-1.png`): Massing: north front-gable mass, south side-gabled mass, west hipped kitchen bay, ell notch for porch.
2. **Iteration 2** (`iteration-2.png`): Openings/features: ribbon of three north-bay windows, upper gable window, shed porch in ell + entry with sidelights, dormer, south/west windows.
3. **Iteration 3** (`iteration-3.png`): Refinement: wide boxed-eave bands, porch half-wall/posts, chimney, breakfast-nook extension, foundation band.

Render viewpoint is the fixed isometric view of `render_gltf_png.py`; facades
facing away are modeled from the same evidence but not visible in the PNGs.
The PNG renderer ignores the wall texture/base colour (walls render beige);
the candidate glTF carries the palette above.

## Gaps / inference

- Diamond-light pattern approximated by cross muntins, no diamond geometry.
- Separate historic garage excluded.
- Breakfast-nook/back-porch extents inferred from text/photos.
- Unseen elevations inferred from text/photo rhythm where the index record
  is silent; labeled inference, not surveyed detail.

## Judge reviews

# JUDGE — 05000883 Gilpatrick--Root House (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 3.5/3/3/4/3.5 = 3.40
- Largest fix (stage 4): Front ribbon triple proud w/ diamond-light discs, solid porch half-wall, south dormer (stage 4).
- Final scores: 3.5/3.5/3.5/4/3.5 = 3.60
- Verdict: **PASS**
- Footprint: IoU 0.80, coverage 0.98, over 41 m2 (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: 1.5-story stucco Cotswold, front gable + side-gabled south bay, porch in ell, steep roofs/boxed eaves match photo/text.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/05000883 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000883.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000883.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
