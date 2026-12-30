---
nrhp_ref: '95001264'
name: Appleton House No. 9
state: montana
county: Lewis and Clark
city: Helena
address: 1999 Euclid Ave.
gers_id: 8408b94a-c28c-47ba-ae8c-987bad422fa6
status: held
publishable: false
held_reason: Rebuild judge held 2026-12-29; see sculpting/95001264/JUDGE.md
lon: -112.06525866
lat: 46.60561406
eave_height_m: 5.09
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001264.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001264.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95001264
quality:
  verdict: held
  held_reason: Rebuild judge held 2026-12-29; see sculpting/95001264/JUDGE.md
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
package: stages.html (zip/S3, not in git)
anchor:
  lon: -112.06525866
  lat: 46.60561406
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-montana.json
  footprint_wkb_hex: 010300000001000000050000000caf24792e045cc0d5e70f72834d474049d0a9752c045cc0b12bd269824d47405b86ee482b045cc08b4347bc864d47401e65694c2d045cc0afff84c4874d47400caf24792e045cc0d5e70f72834d4740
  bbox:
  - -112.0653365
  - 46.6055424
  - -112.0651419
  - 46.6057058
  index_anchor_offset_m: 1.86
---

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
lon/lat -112.0652587, 46.6056141 (`county index.yaml anchor`),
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

## Round 6 (fix loop, stage 6 — sculptor, not judge)

Wall `baseColorFactor` set at stage 6 to red-orange brick (first floor was plain tan), 1st-floor S/E/W windows proud, foundation band. `iteration-6.png` two-panel standard+opposite/principal view; pale shingle upper vs brick lower now reads. `candidate.gltf` = stage 6. Independent re-judge pending — no pass claimed; index/models-by-gers untouched.

## Round 7 (fix loop, stage 7 — sculptor, not judge)

Round-6 judge discrepancies addressed: octagonal bay corner boards, belt
course, glazing front + angled faces both floors; conical peak eave ring,
mid band and finial so bay/cone hierarchy reads over the roof; pale gable
triangles given narrowing shingle courses E/W; main-roof north-slope
shingle courses + ridge cap breaking the dark slab; cross-gable ridge/
eave trim separating it from main roof; porch arches + pediment proud.
`candidate.gltf` = stage 7 (2,670 tris); `iteration-7.png` two-panel
standard+opposite/principal. No self-judge; JUDGE.md, index.yaml and
models-by-gers untouched.

## Round 8 (fix loop, stage 8 — sculptor, not judge)

Judge round-7 largest remaining fix (reduce main-roof visual dominance / clarify cross-gable vs bay hierarchy; windows shard-like; pale gable courses only partly break the triangle) addressed: main roof lightened weathered with shingle courses on both slopes, ridge cap and eave trim; octagonal bay/conical peak hierarchy strengthened with solid glazing and trim mullions both floors (front and angled faces), corner boards, cone eave/mid rings and finial; cross gable separated lower with ridge/eave trim, gable sash and narrowing courses; east/west gable triangles given full narrowing courses; sash windows re-placed solid/proud on all faces; porch arches, pediment, beam and columns strengthened. Footprint plain rectangle with bay/porch proud remains flagged. `iteration-8.png` two-panel standard+opposite/principal. `candidate.gltf` = stage 8 (3,928 tris, 574,526 bytes). No self-judge; JUDGE.md, index.yaml and models-by-gers untouched.

## Judge reviews

# JUDGE — 95001264 Appleton House No. 9 (tranche B, independent blind critical judge)

- Sculptor agent: `fb788487-9e07-40fb-a4d8-c885c544a600`
- Judge agent: `7b2042bf-7522-4b98-82ac-f4cd3fbb4d7c` (independent, did not sculpt; stage-4 fix by judge)
- Method: blind scores from nomination text + photos (cached NPS PDFs) + candidate render/4-view + footprint projection, recorded BEFORE reading sculptor README claims; then claims checked, largest fix applied as stage 4 in `sculpt.py`, rendered `iteration-4-judge.png`, candidate.gltf updated to stage 4 in this sculpting dir only. `models-by-gers/` and `index.yaml` NOT overwritten.
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5 (categories: massing/openings/features/materials/footprintFit, /5)
- Blind scores: 3.5/3/3.5/2.5/3 = 3.10
- Largest fix (stage 4): Upper-storey staggered shingle courses (roof-mat bands) over brick first floor + upper windows proud (stage 4).
- Final scores: 3.5/3.5/3.5/3.5/3 = 3.40
- Verdict: **HELD** — held reason: mean 3.40 < 3.5 after stage-4 fix; upper shingle storey now coursed but still brick-toned (single wall texture), footprint plain rectangle with bay/porch proud (IoU 0.70) - needs two-material upper storey or coordinator waiver
- Footprint: IoU 0.70, coverage 0.97, bay/porch over 60 m2 (model projection vs anchor-registry footprint polygon; overhangs/porches count as over)
- Evidence note: 2.5-story Queen Anne, octagonal bay/conical cap, lattice wrap porch/pediment, steep gable + rear cross gable match photo/text.
- Sources: https://npgallery.nps.gov/AssetDetail/NRIS/95001264 · Text https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95001264.pdf · Photos https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95001264.pdf
- Render caveat: `pipeline/render_gltf_png.py` ignores wall texture/base colour (walls beige in PNG); materials scored from glTF wall texture/palette + roof/accent colours, verified in 4-view render with wall colour applied.
- Stage-5 fix (fix-loop sculptor, same-agent, not a re-judge): two-material upper storey — solid pale shingle cladding (trim) over brick first floor incl. bay uppers and gable ends, thin course lines replacing stage-4 dark bands, upper windows proud once only. `iteration-5.png` rendered, `candidate.gltf` = stage 5 (1,946 tris). Footprint unchanged. Verdict above stands until independent re-judge.

## REJUDGE — round 5 (independent re-judge, 2026-12-29)

- Re-judge agent: `21ecf336-9912-4ed8-8361-ca76e05d41be` (did not sculpt/fix this building)
- Viewed: `iteration-5.png` + prior JUDGE evidence/verdict + README round-5 fix/evidence + candidate bounds/materials.
- Scores (massing / openings / features / materials / footprintFit, /5): 3.5 / 3.5 / 3.5 / 2.5 / 3.0 (mean 3.20)
- Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Note: Pale coursed shingle upper storey reads, but documented red-orange brick first floor renders plain tan (wall has no baseColorFactor); footprint bay/porch proud.
- Verdict: **HELD**

## Round 6 independent blind re-judge (2026-12-29)

Independent re-judge of stage-6 candidate (`iteration-6.png` two-panel +
`candidate.gltf` geometry/materials), scored from nomination text/index
evidence + renders + anchor-registry footprint WKB before reading round-6
sculptor claims; prior JUDGE scores not consulted. Rubric: Footprint fit, Massing/form, Roof, Facade/openings, Identity/materials/detail, each /5.
Pass bar: footprint >= 3, no category < 3, mean >= 3.5. No sculpt/index/
models-by-gers changes by judge; append only.

Scores: Footprint 3.0 | Massing 3.0 | Roof 2.5 | Facade 3.0 | Identity 3.0 | Mean 2.900

Brick lower / pale shingle upper now reads and wrap porch with arches/columns
is present, but the signature two-story octagonal bay + conical peak does not
read on the principal panel, and the roof is a dominant dark slab with an
oversize pale gable triangle; cross-gable/bay hierarchy is muddled.

Footprint verification: Registry WKB: 156 m2 rotated rectangle (bbox 14.9x18.1 m), verified anchor;
main core fits, porch/bays proud max 3.2 m as flagged. No impossibility claim.

**Verdict: HELD**

## Round 7 independent re-judge (2026-12-29, stage 7 candidate)

Independent critical re-judge agent `b8db2ab1-858d-451c-8f2d-70c019604c1b` (did not sculpt/fix this building).
Viewed `iteration-7.png` + candidate.gltf materials/extras/bounds + prior
JUDGE/README evidence. Rubric Footprint/anchor, Massing/roof,
Openings/facade, Detail/material, each /5. Pass bar: footprint >= 3, no
category < 3, mean >= 3.5. Append only; no sculpt/index/models-by-gers edits.
Candidate sha256 c24f68c5402e20ec65317bb837169b7bf7c0d1a3dedfde5c6a59ceb0a0bba6e5.

Scores F/M/O/D: 3.0 / 3.0 / 3.0 / 3.5 = 3.125

Octagonal bay with corner boards/belt/glazing and conical peak with eave ring/finial now read over roof; brick/pale-shingle split and porch arches present. Main roof still a dominant dark slab, cross-gable hierarchy muddled, windows shard-like, pale gable courses only partly break the triangle. Porch/bays proud max ~3.2 m as flagged.

Largest remaining fix: Reduce main-roof visual dominance / clarify cross-gable vs bay hierarchy.

**Verdict: HELD**

## Round 8 independent re-judge (2026-12-29)

- Judge: independent subagent `73e9697a-95cd-4ee3-b4fa-89853c7bb023` (did not sculpt/fix this building); scored from `iteration-8.png` (two-panel standard + opposite/principal), README evidence/gaps/round-8 fix, and prior JUDGE verdicts. Append only; no sculpt.py/candidate/index.yaml/models-by-gers edit by judge.
- Candidate sha256: `8c7e9403dd21487a8660f15986343890c1c1fca4a8abd998f6a2b4560e60d3ec`
- Scores: massingRoof 3.0, openingsBays 3.0, features 3.5, materials 3.5, footprintFit 3.0, mean 3.20
- Pass bar: footprintFit>=3, no category<3, mean>=3.5
- Verdict: **HELD**
- Largest discrepancy: Two-storey octagonal bay with conical peak, brick/pale-shingle split and wraparound porch arches read, but main roof is still a dominant dark slab, cross-gable hierarchy is muddled, side wall is a blank red triangle-artifact plane, and windows remain shard-like.
- Impossible / missing evidence: Footprint plain rectangle with bay/porch proud as flagged; lattice/scrollwork simplified. Failure is mean.
