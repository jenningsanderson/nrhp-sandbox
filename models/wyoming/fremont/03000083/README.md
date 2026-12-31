---
nrhp_ref: 03000083
name: Jackson Park Town Site Addition Brick Row
state: wyoming
county: Fremont
city: Lander
address: 615, 635 and 677 S. Third St.
gers_id: 292e9986-e815-42fa-8095-4aa4ec774023
gers_ids:
- 292e9986-e815-42fa-8095-4aa4ec774023
- 36dca229-3be1-4b4f-9b6d-e13cf39225f7
status: held
held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues; complex-partial: 615+677 modelled of 5 contributing; 635 house
  fragment-only footprint, garages no defensible footprints'
footprint_problem: one-of-several
lon: -108.733052025
lat: 42.827587
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000083
sculpt: sculpt.py
anchor:
  lon: -108.733052025
  lat: 42.827587
  method: footprint-ring-vertex-mean
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 0103000000010000000500000071506793e82e5bc0a4062eeaee694540cf4c309ceb2e5bc061e35531f0694540c9d17712ec2e5bc09e91add3ed69454035351a0ae92e5bc0e0b4858cec69454071506793e82e5bc0a4062eeaee694540
  bbox:
  - -108.7331587
  - 42.8275314
  - -108.7329453
  - 42.8276426
publishable: false
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: 'below judge pass bar (mean 3.2, verdict HELD); ships with quality
    noted, iteration continues; complex-partial: 615+677 modelled of 5 contributing;
    635 house fragment-only footprint, garages no defensible footprints'
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 03000083 - Jackson Park Town Site Addition Brick Row

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself). Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix; stage 4 was the independent judge round, mean 3.1 HELD, see `JUDGE.md`); `candidate.gltf` equals stage 5 (hash-verified). Rendered with `pipeline/manual/render_fit.py` (SE, nomination-photo viewpoint) to `render.png`, visually compared and iterated (677 roof corrected to ridge east-west with clipped gable ends). No generic generator, no photo textures, no Mapillary. Status: **PENDING-REJUDGE** (stage 5), publishable false. **Complex-partial** (see gaps).

## Evidence (nomination Section 7 read; photos viewed)

Digitized Text+Photos (38 photo pages, contact sheet viewed). Five contributing buildings: three 1.5-story brick Arts & Crafts houses + two detached frame garages. 615 (1917, Johnston): red brick, steep front gable, two large projecting sidewall dormers (wood-shingle gable ends), full-width hipped-roof porch on boxed columns, corner entry, large front bay + substantial north bay (three 9-over-1), sandstone lug sills, brown-brick water table, triple windows above porch, tall brick sidewall chimney, enclosed back porch. 635 (1919, Read/Packard): blonde brick, side-gabled roof, cut-away front porch under main roof, front gabled dormer, south shed-roofed bay, end-wall chimney, 1989 rear kitchen/dormer additions, detached two-car garage off rear. 677 (1919, Brower): brown brick, symmetrical facade, centre clipped (jerkinhead) gable with stucco gable end, paired 8-over-1 + small triangular gable windows, large side dormers, square wraparound hipped porch on six battered brick pedestals (one-third enclosed c.1935 with casements), centre entry flanked by large stained-glass cottage windows, north/south bays, large north end-wall chimney, attached rear garage, enclosed rear porch.

## Match decision / footprintProblem evidence

footprintProblem: **one-of-several** — modelled footprints are two of the five contributing buildings. In the row frame (u east/front, v north, angle -16°, from footprint long axes): 615 = candidate 292e9986 (15.7×8.3 m, north end, narrow front-gabled plan matching Section 7/photos); 677 = candidate 36dca229 (south end, 16.3 m wide front, SE porch protrusion in outline), centre v=-50.3 at the same u alignment as 615, confirming row assignment. 635 would sit at v≈-26; the only candidate there is ac537918, a 4.6×7.8 m / 36 m² fragment (u 1.3..5.9, v -29.9..-22.1 in row frame) — too small to root the side-gabled house's scale, so 635 is unmodelled rather than guessed. Stage 5 re-checked the full local Overture extract (`overture-wy-00039.json`, all 26 buildings near the Row) plus match candidates: no other footprint at 635's position, none at either detached-garage position (615's off its southwest corner, 635's off its rear) or 677's attached-garage rear corner, and Section 7 gives no 635 plan dimensions (only its 15×8 ft 1989 kitchen extension), so there is no defensible rooting for 635 or any garage. The large western candidate 4ecd901f (344 m², u -52..-75, v -24..-48) is far behind the row and not any Row building. Anchor = 615 ring vertex-mean, unverified; second footprint embedded in `FOOTPRINTS`.

## Stages

1. Massing: 615 main block + porch strip, steep front gable, porch hip; 677 main block, clipped-gable roof (ridge E-W), wraparound porch bases/hips.
2. Openings/features: porches/columns/pedestals, entries, bays, dormers, chimneys, gable/triangular/cottage windows, enclosed-porch casements, steps.
3. Materials/refinement: water table, sandstone porch caps, foundation bands, wood-shingle (615) and stucco (677) gable panels.
5. Judge fix (mean 3.1 HELD): 635/garage rooting re-tried from local Overture extract + match candidates — fragment only, so all stay **unmodelled and flagged** (above). Red (615, coloured brick texture) vs brown (677, accent material) brick palettes separated and now read in the render; gable shingle/stucco panels shrunk to inset gable trim; sandstone lug-sill strips (615 triple/front-bay/north-bay) and stained-glass cottage-window header strips (677) added; 615 water table now brown brick. Render (SE) viewed: red 615 and brown 677 with the honest 635 gap between them.

## Palette / heights

615 red brick (textured wall), 677 brown brick (flat accent material — no second texture in the 4-material system), cream trim/sandstone, dark shingle roofs, dark glass. Eave ≈4.6 m, 615 ridge 8.4 m, 677 ridge 8.05 m, chimneys to ≈9.0 m — photo-estimated.

## Gaps / unmodelled complex members

**Unmodelled: 635 house, both detached frame garages, 677 attached garage** (complex-partial). Stained glass and brick-bond detail simplified (lug sills/headers now trim strips); dormer and porch-roof forms approximate; 677 brown brick is flat-coloured, not textured. No Mapillary used (NPS photos sufficient for modelled houses; Mapillary would not supply a defensible 635 footprint).

## Judge reviews

# Independent Judge — 03000083 Jackson Park Town Site Addition Brick Row, Lander

Independent critical judge; I did not sculpt this model. Judged 2026-12-30
from cached evidence only (no new NPS fetch, no Overpass): nomination
Text/Photos in the shared Wyoming NPS cache
(`wyoming-2026-12-30/nps-cache/03000083*`, Section 7 read, 615 photo
pages viewed), `README.md`, `sculpt.py`, and `render.png`.

Candidate verification: `candidate.gltf` is byte-identical to
`rounds/stage-3.gltf` (sha256
`1fa969c9dac7b3d55f8a561b79ffb708b399f90f2099b90f0850e2eb1be561e9`);
stages 1 and 2 have distinct hashes, so the stage progression is real.

## Evidence and identity

Section 7 is explicit: the Row is **five contributing buildings** —
three 1½-story brick Arts & Crafts houses (615 Johnston 1917, red brick,
steep front gable, two large projecting sidewall dormers with
wood-shingle gable ends, full-width hipped porch on boxed columns,
corner entry, front and north bays, sandstone lug sills, brown-brick
water table, tall sidewall chimney; 635 Read/Packard 1919, blonde
brick, side-gabled, cut-away porch under the main roof, front gabled
dormer, south shed-roofed bay, end-wall chimney, 1989 rear additions;
677 Brower 1919, brown brick, symmetrical facade, centre clipped
(jerkinhead) gable with stucco end, paired 8-over-1 and triangular
gable windows, large side dormers, wraparound hipped porch on six
battered brick pedestals, centre entry flanked by stained-glass
cottage windows, north/south bays, north end-wall chimney, attached
rear garage) **plus two detached frame garages** (615's off its
southwest corner, visible in the photos; 635's two-car garage off the
rear).

The model builds 615 and 677 only, on footprints 292e9986 (15.7 × 8.3 m,
north end) and 36dca229 (south end, SE porch protrusion in outline),
with the honest gap where 635 belongs. **635, both detached garages,
and 677's attached garage are unmodelled** — the README's reason (only
a 4.7 × 7.9 m fragment at 635's row position, too small to root its
scale) is defensible, but it makes this a complex-partial model of a
five-building listing. It must not pass on the two houses' appearance.

footprintProblem: `one-of-several` (single value; the two modelled
footprints are two of five contributing buildings). Anchor is the 615
ring vertex-mean, unverified; 677 is placed by row-frame offset
(v = −50.3), not by its own anchor.

## Scores

| Category | Score / 5 | Basis |
| --- | ---: | --- |
| Massing | 3.5 | 615 steep front gable + porch hip and 677 clipped-gable (ridge E-W, corrected in iteration) + wraparound porch read correctly in the SE render; docked because the complex's massing is incomplete — the middle house and all garages are absent, so the Row as listed does not exist in the model. |
| Openings | 3.5 | For the two modelled houses: corner entry, front/north bays, triple windows above porch (615); centre entry, cottage windows, 8-over-1 pair, triangular gable windows, enclosed-porch casements (677) all follow Section 7. Sash patterns (9-over-1, 8-over-1, stained glass) are not distinguishable at render scale, and 635's openings are absent entirely. |
| Features | 3.5 | Boxed porch columns, battered pedestals, dormers, chimneys, steps present on both houses; dormer/porch-roof forms approximate, lug sills and decorative brickwork simplified away. |
| Materials | 3.0 | Render walls are pale grey-beige for both houses; red (615) vs brown (677) brick is merged into one code palette and does not read as brick in the render. Wood-shingle (615) and stucco (677) gable panels are present but oversized pale triangles; water table/foundation bands read as generic trim. |
| Footprint | 2.0 | One-of-several: two of five contributing buildings rooted, 635 and both detached garages without defensible footprints and unmodelled, 677 attached garage not separable, anchor unverified. |
| **Mean** | **3.1** | |

## Verdict

**HELD — does not pass.** Ship honest with this quality recorded;
`publishable` should remain false and the held reason should keep
"complex-partial: 615+677 modelled, 635 house and both detached
garages unmodelled."

Pass bar: mean ≥ 3.5, no category < 3, footprint ≥ 3. This model
fails mean (3.1) and footprint (2.0). No category is below 3, but a
two-of-five-buildings model cannot pass however well the two houses
are sculpted.

## Largest discrepancy

Completeness, not detailing: the listing is a row of three houses and
two garages, and the model's centrepiece — 635, the blonde-brick
side-gabled house flanked by 615 and 677 — is a gap, with both
detached garages also missing. The render shows two houses in a field,
not the Brick Row Section 7 describes.

## Other discrepancies

- Brick colour: 615 red, 635 blonde, 677 brown is a defining
  row-level contrast; the model merges 615/677 into one palette that
  renders pale grey, so even the two modelled houses don't read as
  brick.
- 677's stucco gable triangle and 615's wood-shingle gable triangle
  are oversized and uniformly pale, swallowing the gable windows'
  context.
- Stained-glass cottage windows, sandstone lug sills, and decorative
  brickwork are plain dark rectangles / absent.
- Heights (eave 4.6 m, ridges 8.4/8.05 m, chimneys ≈9.0 m) are
  photo-estimated, not documented.
- 677's placement rests on the row-frame offset from 615's anchor;
  if either footprint assignment is wrong, both houses shift together.

## Fixes (in priority order)

1. Root 635 defensibly (better footprint source, aerial/site-plan
   measurement, or documented plan dimensions placed at its row
   position with the provisional placement labelled) and model it:
   blonde brick, side gable, cut-away porch, front dormer, south bay,
   end-wall chimney, 1989 rear additions. Until then keep
   complex-partial held status permanently visible.
2. Model both detached garages and 677's attached garage, or keep
   them named as unmodelled complex members in every surface.
3. Separate the brick palettes (red 615 / brown 677, blonde 635 when
   built) and make brick read in the render, not just in code.
4. Shrink the gable shingle/stucco panels to the gable-end trim
   Section 7 describes; restore lug-sill/cottage-window cues at least
   as trim tone.
5. Verify the 615 anchor and 677 offset against the row alignment.

## Regression / detail check

No stage regression found: stage 1 massing → stage 2
openings/features → stage 3 materials is monotonic and candidate
equals stage 3; the 677 ridge correction (E-W, clipped ends) is a
real fix, not churn. Generic detail check: no invented symmetry or
multiplied regular windows — openings track Section 7 per house.
Silhouette check passes for the two modelled houses (steep front
gable vs clipped centre gable are correctly distinct); the failure is
the missing middle silhouette, not a wrong one.

## Re-judge (stage 5)

Independent re-judge; I did not sculpt or fix this model. Judged from
README, sculpt.py, render.png, and the stage-4 judge record above.
Candidate verification: `candidate.gltf` is byte-identical to
`rounds/stage-5.gltf` (sha256
`6b96adcd7bd36f28de8703da74697e3d200afa3681caa7ceae46c2fe0e08f4f7`),
distinct from stages 1–3.

Identity: Jackson Park Town Site Addition Brick Row, Lander — five
contributing buildings (615, 635, 677 houses + two detached garages).
Model builds 615 and 677 only; 635, both detached garages, and 677's
attached garage remain unmodelled. Stage-5 re-check of the local
Overture extract found only a fragment at 635's position and no garage
footprints, so the omission is honest but this remains
**complex-partial** and must not pass on the two houses' appearance.
footprintProblem: `one-of-several` (single value allowed).

| Category | Score / 5 | Basis |
| --- | ---: | --- |
| Massing | 3.5 | 615 steep front gable and 677 clipped gable/wraparound porch read in render; complex massing incomplete — middle house and garages absent. |
| Openings | 3.5 | Modelled houses follow Section 7 (bays, triple/cottage/triangular windows, entries); sash/stained-glass detail simplified, 635 openings absent. |
| Features | 3.5 | Porches, columns/pedestals, dormers, chimneys present; lug-sill/cottage-header trim strips added stage 5; forms still approximate. |
| Materials | 3.5 | Red 615 vs brown 677 now separated and read as brick in render (was pale grey); 677 flat-coloured, gable panel still prominent. |
| Footprint | 2.0 | One-of-several: two of five contributing buildings rooted; 635/garages unrootable fragment/none; anchor unverified. |
| **Mean** | **3.2** | |

### Verdict

**HELD — does not pass.** Pass bar: mean ≥ 3.5, no category < 3,
footprint ≥ 3. Fails mean (3.2) and footprint (2.0). Complex-partial
status must stay visible; publishable remains false.

### Largest remaining discrepancy

Completeness: 635 (blonde-brick side-gabled middle house) and all
garages are still a gap — the render is two houses, not the five-
building Brick Row. No defensible footprint was found stage 5, so
this is an evidence limit, not a sculpting shortcut, but it caps
the verdict regardless of detailing.

Per-fix regression/detail check: brick separation — no regression,
both houses now dark brick tones, distinction modest but present;
gable panels shrunk to inset trim — no silhouette regression;
lug-sill/header strips added without multiplying windows or
inventing symmetry; water table brown — consistent. No stage
regression; candidate == stage-5 verified above. Next: root 635/
garages from a sourced plan/aerial measurement or keep held.
