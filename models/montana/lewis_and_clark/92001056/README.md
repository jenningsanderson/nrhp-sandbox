---
nrhp_ref: '92001056'
name: Kemna, Herman, House
state: montana
county: Lewis and Clark
city: Helena
address: 635 First St.
gers_id: 4c914a5f-25e8-4450-9dac-70df0496e1a3
status: finished
publishable: true
held_reason: null
lon: -112.0298918
lat: 46.5798152
eave_height_m: 4.73
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001056.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001056.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001056
quality:
  verdict: finished
  held_reason: null
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.0298918
  lat: 46.5798152
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 010300000001000000050000007c7f83f6ea015cc0672618ce354a474083bef4f6e7015cc0c72e51bd354a4740cb845feae7015cc0e2ab1dc5394a4740ac0320eeea015cc0b32781cd394a47407c7f83f6ea015cc0672618ce354a4740
  bbox:
  - -112.029966
  - 46.579765
  - -112.02978
  - 46.579889
  index_anchor_offset_m: 1.97
---

# 92001056 — Kemna, Herman, House (rebuild from scratch, tranche B)

Bespoke sculpting script: `sculpt.py` (stages 1 massing / 2 openings+features /
3 refinement). Outputs in this directory: `iteration-1.png`, `iteration-2.png`,
`iteration-3.png` (rendered with `pipeline/render_gltf_png.py`) and
`candidate.gltf` (stage 3). This rebuild does **not** overwrite
`models-by-gers/` or `index.yaml`; promotion is a separate coordinator step.
Old `pipeline/manual/92001056.py` was read as evidence (docstring) only;
no geometry was copied. No generic generator, no photo textures.

## Evidence (county index synthesis/photo record)

- "house is two stories high, and composed of distinct masses with a multi-planed roofline which combines gambrel, gable, shed and hip roofed elements"
- "entirely sided with wooden, square butt shingles which were originally unpainted"
- "large, open, semi-circular veranda with steps fully spans the north side, and is supported on round columns"
- "veranda is emphasized by a gabled, second floor balcony with an elliptical opening centered above it"
- "On both the northeast and northwest corners, square towers are set diagonally to the planes of the main block"
- "Both are capped with pyramidal roofs"
- "two-story, gambrel-roofed massing dominates the east elevation"
- "eyebrow-like dormer projection covers recessed tripartite windows"

NPS: https://npgallery.nps.gov/AssetDetail/NRIS/92001056 ·
Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001056.pdf ·
Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001056.pdf

## Materials / palette

Dark square-butt wood shingles walls+roof (clapboard texture), rubblestone daylight basement (trim band), stained glass as blue-grey accent. Writer materials are wall (textured) / roof / trim (cream,
fixed) / accent only, so secondary materials are approximated with those
four and labeled here. Heights: eave 6.7 m, total 10.2 m.
Eave 6.7/central ridge ~9.6/NE tower 10.2 from ceilings+photo; Overture ML 4.73m not an eave, flagged.

## Anchor

GERS `4c914a5f-25e8-4450-9dac-70df0496e1a3`. Sculpt origin = Overture footprint ring vertex-mean,
lon/lat -112.0298918, 46.5798152 (`county index.yaml anchor`),
never the NRHP locator point. Local frame u at 0° from east,
v = u + 90°; plan x=east, y=north, glTF [x, height, -y]. Footprint via
`manual_lib.footprint` when its cache is present, else anchor-registry WKB,
re-rooted at the vertex-mean either way.

## Improvement each round

1. **Iteration 1** (`iteration-1.png`): Massing: central block, east gambrel mass, diagonal square NE/NW corner towers with pyramidal caps, multi-planed gable/gambrel roofs.
2. **Iteration 2** (`iteration-2.png`): Openings/features: semicircular veranda deck/columns/roof, elliptical balcony opening, tower circular opening, tripartite + 9/1 windows, eyebrow dormer.
3. **Iteration 3** (`iteration-3.png`): Refinement: veranda rail/entablature, engaged tower corner columns, basement band, stone chimney, oval stained-glass discs, steps.

Render viewpoint is the fixed isometric view of `render_gltf_png.py`; facades
facing away are modeled from the same evidence but not visible in the PNGs.
The PNG renderer ignores the wall texture/base colour (walls render beige);
the candidate glTF carries the palette above.

## Gaps / inference

- Provisional/low-confidence plain-rectangle footprint; tower/veranda placement from text+photos.
- Garage (second contributing building) not modeled.
- Stained glass flat accent; shingle hue from B/W tonal value.
- West/south secondary window positions approximate.
- Unseen elevations inferred from text/photo rhythm where the index record
  is silent; labeled inference, not surveyed detail.

## Judge reviews

# JUDGE — 92001056 Kemna, Herman, House (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 3/2.5/3/4/4 = 3.30
- Largest fix (stage 4): Enlarged elliptical balcony opening, tripartite windows, tower large lights, east gambrel upper pair, oval stained glass (stage 4).
- Final scores: 3/3.5/3.5/4/4 = 3.60
- Verdict: **PASS**
- Footprint: IoU 0.86, coverage 0.98, over 28 m2 (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: Semicircular veranda, diagonal square towers w/ pyramidal caps, dark shingle, gambrel east mass match; provisional/low-confidence rectangle footprint remains a match flag for coordinator, geometry fit itself is good.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/92001056 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001056.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001056.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
