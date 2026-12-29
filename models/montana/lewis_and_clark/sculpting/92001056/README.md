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
lon/lat -112.0298918, 46.5798152 (`models/model-anchors.json`),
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
