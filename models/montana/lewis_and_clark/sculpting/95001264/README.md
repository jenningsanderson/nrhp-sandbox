# 95001264 — Appleton House No. 9 (rebuild from scratch, tranche B)

Bespoke sculpting script: `sculpt.py` (stages 1 massing / 2 openings+features /
3 refinement). Outputs in this directory: `iteration-1.png`, `iteration-2.png`,
`iteration-3.png` (rendered with `pipeline/render_gltf_png.py`) and
`candidate.gltf` (stage 3). This rebuild does **not** overwrite
`models-by-gers/` or `index.yaml`; promotion is a separate coordinator step.
Old `pipeline/manual/95001264.py` was read as evidence (docstring) only;
no geometry was copied. No generic generator, no photo textures.

## Evidence (county index synthesis/photo record)

- "two and a half story residence constructed in Queen Anne style"
- "brick masonry on the first floor with wood frame construction on the upper level"
- "Unpainted red-orange brick composes the first floor exterior, while the upper level is finished with staggered-butt wood shingles"
- "roof is a fairly steep gable across the central core, with a lower cross gable projecting to the rear"
- "primary facade features a two story octagonal bay, rising to a conical peak"
- "wooden porch heavily trimmed with lattice work and bentwood openings enriches this facade and wraps the northwest corner"
- "central pediment with floral scrollwork crowns the porch"
- "west side, a similar low relief bay projects. This bay is octagonal at the base, and square above"

NPS: https://npgallery.nps.gov/AssetDetail/NRIS/95001264 ·
Text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001264.pdf ·
Photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001264.pdf

## Materials / palette

Red-orange brick first floor (brick texture) with shingle upper storey represented by storey-divide band only (full two-tone band slashed in painter render, removed), steep shingled gable, lattice porch trim cream. Writer materials are wall (textured) / roof / trim (cream,
fixed) / accent only, so secondary materials are approximated with those
four and labeled here. Heights: eave 6.0 m, total 9.2 m.
Eave 6.0/ridge 9.2 from Design No.521 story heights+photo; Overture ML 5.09m near eave, flagged.

## Anchor

GERS `8408b94a-c28c-47ba-ae8c-987bad422fa6`. Sculpt origin = Overture footprint ring vertex-mean,
lon/lat -112.0652587, 46.6056141 (`models/model-anchors.json`),
never the NRHP locator point. Local frame u at -20.3° from east,
v = u + 90°; plan x=east, y=north, glTF [x, height, -y]. Footprint via
`manual_lib.footprint` when its cache is present, else anchor-registry WKB,
re-rooted at the vertex-mean either way.

## Improvement each round

1. **Iteration 1** (`iteration-1.png`): Massing: 2.5-story core, central octagonal bay prism + conical cap, steep core gable + rear cross gable, side bay masses.
2. **Iteration 2** (`iteration-2.png`): Openings/features: wrap porch deck/columns/arched openings, bay parlor + enclosed balcony windows, stair-bay and side windows, rear windows/door.
3. **Iteration 3** (`iteration-3.png`): Refinement: two-tone shingle upper band, lattice frieze, central porch pediment, exterior rear chimney, porch rails.

Render viewpoint is the fixed isometric view of `render_gltf_png.py`; facades
facing away are modeled from the same evidence but not visible in the PNGs.
The PNG renderer ignores the wall texture/base colour (walls render beige);
the candidate glTF carries the palette above.

## Gaps / inference

- Footprint plain rectangle; octagonal bay/porch/side bays from text+photos, porch proud.
- Balcony glass-enclosed as in photos, not original open form.
- Lattice/scrollwork simplified frieze + arches; art glass flat accent.
- Rear garage/shop non-contributing, not modeled.
- Unseen elevations inferred from text/photo rhythm where the index record
  is silent; labeled inference, not surveyed detail.

## Round 5 (fix loop, stage 5)

Applied JUDGE held reason non-additively (stage 5 in `sculpt.py`,
`iteration-5.png`, `candidate.gltf` = stage 5; stages 1–4 preserved,
stage-4 dark course bands suppressed at stage 5): two-material
storeys within the writer's four materials — brick-textured wall =
red-orange brick first floor, trim/cream = pale staggered-butt
shingle cladding solid over the whole upper storey, octagonal-bay
upper, west/east bay uppers and gable ends (photo: pale shingles
against brick), with thin dark course lines for the stagger and
upper windows re-placed proud of the cladding once only. Footprint
unchanged (plain rectangle, bay/porch proud, as flagged). Same-agent
fix loop; independent re-judge pending — no pass claimed here.
