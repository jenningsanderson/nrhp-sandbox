---
nrhp_ref: '76001948'
name: Basin Republican-Rustler Printing Building
state: wyoming
county: Big Horn
city: Basin
address: 409 W. C St.
gers_id: d47a2f9c-b850-4d5a-b22d-27a362f0519b
status: held
lon: -108.03969432
lat: 44.38085253
eave_height_m: 5.3
total_height_m: 5.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001948.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001948.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001948
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues; reassigned to named footprint; front width/footprint conflict
    unresolved
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.03969432
  lat: 44.38085253
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000007000000a21d818989025bc0e3b732f2c3304640cbadff298b025bc0a2f6b6f4c33046406572c5208b025bc04a479451c0304640b36b312e8b025bc064535337bc304640c07b478d89025bc03ad4a535bc3046402bbc708c89025bc069ae2e02be304640a21d818989025bc0e3b732f2c3304640
publishable: false
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues; reassigned to named footprint; front width/footprint conflict
  unresolved
---

# 76001948 - Basin Republican-Rustler Printing Building

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself; final clean script builds stage 5 exactly). Rounds saved in
`rounds/stage-1.gltf` (massing), `stage-2.gltf` (+openings/features),
`stage-3.gltf` (+materials/refinement), `stage-5.gltf` (judge fix; no stage-4, judge gate). Rendered with
`pipeline/render_gltf_png.py` (`render.png`). No generic generator, no photo
textures. Index/county README are the coordinator's; not touched here.
Status: **HELD at stage 3; stage 5 PENDING-REJUDGE**.

## Evidence

Nomination: one-storey masonry/frame, 30.5x80 ft, faces north, common wall east; beige face-brick north face, two plate-glass sets (four square panes each), plain trim, linear panel of ten rectangular windows, painted 'Basin Republican-Rustler Printing' sign above. Photo 1 (north face from east) viewed.

## Match decision

REASSIGNED: point-in candidate 40b39586 (661.4 m2, score 90) is the merged block west and contradicts stated 30.5x80 ft; named footprint d47a2f9c 'Basin Republican-Rustler Printing Building' (205.1 m2, ~7.9x26.3 m, 33.4 m from NRHP point, name-sim 1.00) accepted on name+dimensions. East notch in outline retained.

## Stages

1. Massing/roof form rooted in the Overture footprint.
2. Openings/features per evidence above.
3. Materials/refinement (trim, bands, parapet/coping, surface courses).
   Candidate = stage 5, PENDING-REJUDGE.

## Stage 5 judge fix (pending re-judge)

Facade heights reallocated to Photo 1: tall dark two-line painted sign panel (3.92-5.28 m, upper quarter) above ten-light transom, coping only above, total 5.5 m; plate-glass sets narrowed to 2.4 m clear of central door, wood framing/separators, panelled bulkheads, 2x2 four-square-pane muntins; plain trim course glass-to-transom; east common-wall parapet return expressed; roof slab toned/inset behind parapet. Render rotated to north-face photo viewpoint. Regression check: opening counts unchanged (2 sets, door, 10 transom lights), no door/glass overlap. Footprint front 7.9 m vs nomination 30.5 ft (9.3 m) retained as Overture root, flagged.

## Palette / heights

Facade to coping 5.5 m: plate glass to 2.72 m, transom 3.18-3.72 m, dark sign panel 3.92-5.28 m (Photo 1; no Overture height).

## Gaps

Side/rear openings not described or photographed — none invented; entry position from Photo 1; sign as ticks, not lettering.

## Judge reviews

# Judge — 76001948 Basin Republican-Rustler Printing Building (stage 3)

Independent judge, not the sculptor. Judged against nomination Section 7
(30.5×80 ft one-storey masonry/frame, faces north, common wall east, beige
face-brick north face, two plate-glass sets of four square panes, plain trim,
linear panel of ten rectangular windows, painted sign above) and Photo 1
(north face). Triangulation/panel seams in renders discounted as render
artifacts, not geometry. Pass bar: mean ≥3.5, no category <3, footprint ≥3.

| Category | Score |
|---|---|
| Massing | 3.0 |
| Openings | 3.0 |
| Features | 2.5 |
| Materials | 3.0 |
| Footprint | 3.0 |
| **Mean** | **2.9** |

Verdict: HELD

Identity flag: REASSIGNED match — point-in candidate rejected as merged block,
named footprint d47a2f9c accepted on name+dimensions; anchor unverified.
Footprint 7.9×26.1 m vs nomination 9.3×24.4 m (30.5×80 ft): front ~15%
too narrow, depth ~7% too long.

## Largest discrepancy

The identity-defining sign zone is compressed away. In Photo 1 the painted
"Basin Republican-Rustler / Printing" panel is a tall, dark, two-line band
occupying roughly the upper quarter of the north face, above the ten-light
transom panel. The model gives it a 0.55 m strip with a single row of small
dark ticks between the transom (top 4.05 m) and a blank 0.5 m parapet, so
from any distance the front reads as a plain parapet block, not this
building. Facade vertical allocation (plate glass / transom / sign /
parapet) does not match the photo even though total height (5.1 m) is close.

Other findings: opening counts are right (2 plate-glass sets, central entry,
10 transom lights), but the 1.1 m door overlaps each 2.6 m plate-glass set
by ~0.11 m per side — the photo has wood-panelled separators and panelled
bulkheads below the glass, neither modelled. Four-pane division of each set
is only a centre mullion. Long side/rear walls are blank beige with a dark
flat roof slab fully exposed; no evidence was invented there, which is
honest, but the east common-wall condition and any parapet return are not
expressed. Beige brick colour is plausible; sign should read dark-on-light
as a panel, not ticks on brick.

## Fixes

1. Reallocate facade heights: raise total/parapet and give the sign a tall
   dark panel with two rows of lettering relief above the transom; shrink
   the blank parapet band to a coping.
2. Narrow/shift the plate-glass sets so they clear the central door; add
   wood storefront framing, separators, and panelled bulkheads below glass.
3. Add the horizontal+vertical muntin division making four square panes
   per set, and a plain trim course between glass and transom as described.
4. Express the east common-wall/parapet return and tone the roof slab so it
   reads as a roof behind parapet, not a lid; re-check width against the
   30.5 ft nomination dimension before accepting the 7.9 m front.

## Re-judge (stage 5)

Independent judge, not the sculptor/fixer. Judged against nomination Section 7, cached Photo 1 (north face), README/JUDGE evidence, `render.png`, and `sculpt.py` (to separate geometry from render triangulation: the X-diagonals across plate glass and the large triangular panel seams on side walls/roof are render triangulation, discounted; the sign letter-ticks, muntins, bulkheads and coursing bands are real geometry). Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf` (sha256 0d4cc4df...).

Identity flag: **reassigned** — point-in candidate rejected as merged block; named footprint accepted on name+dimensions, anchor unverified. Identity is plausible but not point-verified, flagged separately from geometry scores.

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 3.5 |
| Features | 3.0 |
| Materials | 3.0 |
| Footprint | 3.0 |
| Mean | 3.1 |

Verdict: HELD

Pass-bar assessment: mean 3.1 < 3.5, so fails despite no category <3 and footprint =3. Ship with quality noted; iterate.

## Largest remaining discrepancy

The north front is now correctly allocated in section, but the building still does not read as Photo 1 at map/render distance: the 7.9 m front (vs nomination 30.5 ft / 9.3 m, ~15% narrow) is a small end cap on a 26 m blank beige block whose dark flat roof slab and regular large-panel side coursing dominate every oblique view. The tall dark sign panel is present (3.92-5.28 m), but its two rows of solid rectangular ticks render as a black-and-white checker/fragmented band, not painted lettering on a dark panel with a brick margin above; in Photo 1 substantial brick parapet remains above the sign, here coping sits almost directly on it. East common-wall condition is only a parapet return on an otherwise free-standing blank side wall.

Stage-3 comparison / prior fixes: **improved, not regressed** (stage-3 mean 2.9 -> 3.1). Fix 1 (sign reallocation) addressed in heights, only partly in legibility. Fix 2 (plate glass clear of door, wood separators, panelled bulkheads) addressed. Fix 3 (2x2 four-square muntins, plain trim course) addressed. Fix 4 (east parapet return, roof toned/inset, width re-check) partly addressed: return expressed and roof inset, but roof slab still reads as an exposed dark lid and the 7.9 m width is retained unresolved.

Regression/detail check: opening counts and regularity preserved (2 plate-glass sets, central door clear of glass, 10 transom lights in even rhythm, no overlaps). No invented side/rear openings, chimneys, dormers or signage beyond evidence. Complexity added (bulkhead panels, letter ticks) is evidence-based, but tick blocks are too solid/regular and create a checker silhouette detail error. Bay rhythm on the front is correct; side-wall panel grid is complexity without evidence and should not read as masonry coursing.

Concrete next fixes if HELD: (1) restore a brick parapet margin above a slightly lower sign panel and make lettering relief thinner/sparser (or a plain dark panel) so it stops checkerboarding; (2) suppress/soften side-wall panel grid to subtle brick coursing and lower/darken-inset the roof further behind parapet, or add evidenced parapet depth; (3) resolve the 7.9 vs 9.3 m front width against imagery/latest Overture and record whether outline or nomination governs; (4) re-render from Photo 1's street-level north-east viewpoint, not a high oblique that hides the hero front.
