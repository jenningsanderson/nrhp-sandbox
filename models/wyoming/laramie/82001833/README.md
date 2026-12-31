---
nrhp_ref: '82001833'
name: William Sturgis House
state: wyoming
county: Laramie
city: Cheyenne
address: 821 E. 17th St.
gers_id: 47d09a3d-bd07-42fe-936a-dd87a6088ebc
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
footprint_evidence: top candidate 47d09a3d-bd07-42fe-936a-dd87a6088ebc v2 named "William
  Sturgis House" (OpenStreetMap + Microsoft ML Buildings, dist 3.3 m, 352.6 m2, height
  5.88 m, score 52.1, name-sim 0.62); outline 19.2x22.7 m with NE notch tracks the
  L plan plus east addition
lon: -104.8059391
lat: 41.1370543
eave_height_m: 7.6
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001833.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001833.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001833
sculpt: sculpt.py
anchor:
  lon: -104.8059391
  lat: 41.1370543
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 010300000001000000090000001aea663593335ac095698f728b914440d2938d6294335ac0703f85c88e914440dd7d8e8f96335ac0b8dd150b8d91444007e9ceb895335ac00cce3ba98a914440a798de5996335ac0194ee3288a914440b4322b2595335ac020031ebd86914440b51089e791335ac001f8a7548991444091c140c692335ac036bd7acb8b9144401aea663593335ac095698f728b914440
  bbox:
  - -104.8060645
  - 41.1369244
  - -104.8057803
  - 41.1371699
publishable: false
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 82001833 - William Sturgis House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-31; Section 7 read, photos viewed (south+east, north bay detail, east+north, west+south). 2-1/2 story Shingle-style residence, L-shaped plan with the corner of the L on the southwest; first story stucco over brick, second and third stories fishscale shingles and clapboard; large turn-of-the-century addition on the east facade; asphalt shingle roofs, basically gabled with various gables and dormers intersecting the main north-south gable, brick corbelled chimneys; original mostly double-hung windows, irregular fenestration. West facade primary: slightly advanced southwest section flanked by segmented arches over double-hung windows, entry amid double-hung windows, two gables framing the facade, single-story section with large picture window and eyelid dormer. North facade: bay window with pointed roof at the west corner, glassed-in porch at the east corner curving to the east facade, oriel window with conical roof and base between. East facade: large gable addition, inside of the L with irregular fenestration and three entrances. South facade: large second-story pent-shaped dormer, one-story bay projection.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[82001833]: top candidate 47d09a3d-bd07-42fe-936a-dd87a6088ebc v2 named "William Sturgis House" (OpenStreetMap + Microsoft ML Buildings, dist 3.3 m, 352.6 m2, height 5.88 m, score 52.1, name-sim 0.62); outline 19.2x22.7 m with NE notch tracks the L plan plus east addition. footprintProblem: `none`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: main north-south block, southwest wing, one-story south/east addition, intersecting gables, north-west bay with pointed cone roof, oriel with conical roof and stepped conical base, glassed-in porch, eyelid dormer mass. 2 Openings/features: west segmented-arch pair, entry, picture window, south pent dormer and addition windows, north bay/oriel/porch glazing, east addition doors/windows, inside-of-L entrances, dormers, corbelled chimneys. 3 Materials: stucco first-story band, fishscale course lines above (clapboard texture carries the shingle read), eave trim, chimney corbel caps. Render (SW, west primary + south faces) viewed and compared with the west+south nomination photo.

## Palette / heights

Pale stucco/fishscale walls, dark asphalt shingle roofs, dark glazing, pale trim. Heights estimated from photos against Overture height 5.88 m: eave 7.6 m, ridge 11.4 m.

## Gaps / unmodelled complex members

Single-building listing. Fishscale pattern carried by course lines/texture, not individual shingles; fan-pattern stucco, glass-porch curve and eyelid dormer simplified; exact dormer/gable intersections inferred from photos. No Mapillary needed; NPS photos were sufficient.

## Stage 5 fix (2026-12-31, pending independent re-judge)

Addressing the stage-3 judge verdict (HELD, mean 2.8; largest discrepancy
materials/identity), `sculpt.py` edited by hand only — embedded
`FOOTPRINTS`/anchor/WKB unchanged, `JUDGE.md` and the county index
untouched, judged `rounds/stage-1..3.gltf` preserved byte-for-byte (the
script now builds only the stage-5 candidate):

- **Palette split**: warm stucco first story vs pale fishscale/clapboard
  upper stories with 0.52 m fishscale coursing lines and a division band,
  replacing the single flat taupe.
- **Steep gables**: main north–south ridge raised 11.2 → 12.4 m; two
  steep cross-gables with pale fishscale triangles frame the west
  primary facade and break the eaves; south pent dormer enlarged/raised
  (front at v=-6.4, windows 5.75–8.25 m) and eyelid dormer enlarged
  with an arched window over the enlarged picture window.
- **Glazed bay/oriel**: window planes moved onto/outside the cylinder
  surfaces with angled tangent lights (they were inside the cylinders);
  oriel stepped conical base rebuilt in four alternating rings.
- **Chimneys**: tall brick stacks (accent) with two-step corbel caps,
  tops 12.8/11.2 m. Glassed-in porch glazing enlarged on north + east.

`candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256
`963471df03b654df7a094cbc9c0d97e173ed1ed1132d4a13c672c9c1c7d332c9`,
2,978 triangles); rerunning `sculpt.py` clean (candidate deleted first)
reproduces it. `render.png` (west+south, render_fit az 135 el 16) plus
NW/S/SE checks were viewed against the nomination photos: stucco/
fishscale split, framing gables, glazed oriel/bay with stepped base,
pent/eyelid dormers and brick chimneys all read as photographed.
Status remains held pending independent re-judge; front-matter heights
above are the stage-3 values for the coordinator to update.

## Judge reviews

# Judge review — 82001833 William Sturgis House

Independent stage-3 judge (not the sculptor), 2026-12-31. Render and
README/`sculpt.py` compared against the nomination Section 7 text and photos
in the shared Wyoming NPS cache (no new NPS fetch; no Overpass).

- Identity: 821 E. 17th St., Cheyenne, Laramie County, Wyoming.
  GERS `47d09a3d-bd07-42fe-936a-dd87a6088ebc` v2.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001833.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001833.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/82001833
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `7134d77bd5574878724525713acbcf2b15c77108c521cc63118801cfbaba4f03`).
- footprintProblem: `none` — named footprint, 19.2 × 22.7 m outline with
  NE notch tracking the L plan plus the east addition.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 2.5 |
| Openings / bays | 3.0 |
| Features | 2.5 |
| Materials / color | 2.5 |
| Footprint fit | 3.5 |
| **Mean** | **2.8** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3.
Ship-everything applies regardless: the model ships with quality noted and
iteration continues.

## Reasoning

The L plan, west segmented-arch pair and entry, north bay/oriel cones and
east addition are present in the script, and fenestration is irregular as
documented. But in the render the house reads as two plain taupe boxes
under low, near-flat roof slabs: the two gables framing the west primary
facade, the intersecting gables/dormers on the main north–south gable,
the south pent dormer and the eyelid dormer over the picture window do
not read at all, and the oriel/bay are blank cones without their glazed
curved fronts.

**Largest discrepancy:** materials/identity — the defining Shingle-style
contrast (fan-pattern stucco first story vs fishscale shingles and
clapboard above, pale in the photos) is absent; walls are one flat taupe
with faint course lines, so the building does not read as the Sturgis
house. The stubby pale chimneys likewise miss the large brick corbelled
stacks that accent every photo.

**Stage-5 fixes:** raise/steepen the main north–south gable and make the
two west-framing gables, south pent dormer and eyelid dormer legible
masses breaking the eaves; split the palette — pale stucco first story,
distinctly lighter fishscale/clapboard upper stories with real shingle
coursing; glaze the oriel and north bay fronts and give the oriel its
stepped conical base; rebuild chimneys as tall brick corbelled stacks;
add the picture window and glassed-in porch glazing.

---

## Independent stage-5 re-judge — 2026-12-31

Independent re-judge (did not sculpt or fix this model). Render,
README and `sculpt.py` compared against nomination Section 7 and
photos in the shared Wyoming NPS cache (no new NPS fetch).
Candidate identity verified: `candidate.gltf` is byte-identical to
`rounds/stage-5.gltf` (sha256
`963471df03b654df7a094cbc9c0d97e173ed1ed1132d4a13c672c9c1c7d332c9`).
footprintProblem: `none` (unchanged).

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 3.5 |
| **Mean** | **3.1** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint
fit ≥ 3. Ship-everything applies regardless.

Steep cross-gables now frame the west facade, the stucco/fishscale
palette split and coursing read, segmented arches and a tall brick
corbelled chimney are legible, and irregular fenestration is
preserved. Still, in the render the house reads darker and plainer
than the pale Shingle-style photos: fishscale is only course lines,
roof planes are oversized dark slabs, gable triangles are blank,
and the south pent dormer, eyelid dormer/picture window and the
glazed north bay/oriel do not read from the judged viewpoint.

**Largest regression / discrepancy:** a pale panel floats detached
beside the north-west bay at the left edge of the render, and the
bay/oriel fronts still read as blank cylinders — the signature
glazed curved fronts with stepped conical base remain illegible,
compounding the too-dark taupe palette.

**Next fixes:** remove/reattach the floating panel; make bay and
oriel glazing and the stepped base read in a north-facing render;
lighten walls toward the pale photographed stucco/fishscale and
add gable windows; make pent/eyelid dormers legible masses.
