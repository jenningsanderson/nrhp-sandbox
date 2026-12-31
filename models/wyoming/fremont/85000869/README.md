---
nrhp_ref: '85000869'
name: Atlantic City Mercantile
state: wyoming
county: Fremont
city: Atlantic City
address: '100 E. Main St. (nomination: Rt. 62, Box 260)'
gers_id: f3e8324b-1329-4eb2-8e27-7f2adf9ba55c
status: finished
held_reason: null
footprint_problem: too-big — reassigned-named identity confirmed at 100 E. Main (NRHP
  point ~1 km south, zero candidates); outline includes porch + east shed, main block
  modelled at documented 30x60 ft inside it
lon: -108.7303386
lat: 42.4965032
eave_height_m: 3.66
total_height_m: 5.49
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000869.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000869.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000869
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 4.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -108.7303386
  lat: 42.4965032
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (local extract overture-wy-00039.json)
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000008000000d53c47e4bb2e5bc05c3eed4b913f4540aac8320ebf2e5bc050ec57f0913f45401bc69393bf2e5bc0f4b3475e8c3f4540d91b21a8bf2e5bc05fe003858b3f4540b7aa3649bd2e5bc0541edd088b3f4540cfd5fb32bd2e5bc0dce742f68b3f45401dbbfa67bc2e5bc05f3c28cd8b3f4540d53c47e4bb2e5bc05c3eed4b913f4540
  bbox:
  - -108.7304478
  - 42.4964305
  - -108.730218
  - 42.4966412
publishable: true
---

# 85000869 - Atlantic City Mercantile

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-5.gltf`, byte-identical; stages 1-3 preserved). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SW view; front view also checked) and visually compared with nomination photos 1/3/5. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-REJUDGE** after stage-5 fix (judge mean 3.1 HELD), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 read, photos viewed (winter 1984, Mike Massie: south false front with porch/wagon wheels, rear view with long gable + east shed addition, SW view with west bay window). 1893 one-story adobe-brick mercantile, metallic siding imprinted to imitate rusticated stone, rectangular false-front parapet (south facade documented 18x30 ft), layered cornice with three flower-round protrusions over three plain pilasters, offset recessed double entry with transom flanked by multi-paned display windows, frame porch overhang + boardwalk added later, medium gable roof of board-and-batten planks with two chimneys, sides ~12 ft high x 60 ft long, north gable 12 ft at corners / 18 ft at centre with three windows, west side three windows + bay window + door, 1960s one-story shed-roof east addition in weathered wood with green shingles over the older metallic siding.

## Match decision / footprintProblem evidence

Match file (`wyoming-matches.json`, Overture 2026-12-16.0) has **zero candidates**: the NRHP point (-108.73047, 42.48747) lies ~1 km south of Atlantic City's Main Street; nearest Overture footprint in the local extracts is 532 m from that point. The building is extant at **100 E. Main St.** — web evidence labelled: Wind River visitor listing gives exact location 42.496458, -108.730332 and the Mercantile as a bar/restaurant (windriver.org venue page, searched 2026-12-30); Fremont County Commission minutes 2026-03-10 renew a liquor licence for "Atlantic City Mercantile Inc. - 100 E Main St Atlantic City" (fremontcountywy.gov), so it was operating in 2026, not demolished. Scanning local extract `overture-wy-00039.json` around that address found a footprint **named "Atlantic City Mercantile"** (f3e8324b, version 2, OSM+Microsoft ML, height 4.83 m) 9 m from the listed location — accepted as defensible/reassigned. footprintProblem: footprint bbox ~20.0x23.7 m exceeds the documented 30x60 ft (9.1x18.3 m) main block; the outline evidently includes the south porch and the east shed addition (and the nomination's 30 ft facade width looks understated against the photo proportions). Modelled as main gabled block + false front + east shed within the outline. Anchor unverified.

## Stages

1 Massing: footprint prism to 12 ft eave, N-S gable roof to 18 ft, east shed roof, false-front parapet panel. 2 Openings/features: south entry/transom/display windows, west windows/door/bay, north windows, east-addition door/windows, porch roof/posts/boardwalk/rail/wagon-wheel discs, two chimneys, steps. 3 Materials: layered cornice, three pilasters with flower-round discs + caps, unlettered dark sign panel, rock foundation band, eave trim. Render (SW) viewed: false front, porch with wheels, bay window and long gable read correctly; wagon wheels are solid discs, sign unlettered.

## Palette / heights

Light-grey metallic siding false front, weathered-wood sides/rear/shed, green-shingle shed roof, dark board-and-batten roof. Documented heights: eave 3.66 m (12 ft), false front/ridge 5.49 m (18 ft); main block 9.14x18.29 m (30x60 ft).

## Gaps / unmodelled complex members

Sign lettering not modelled (shaped unlettered signs); anchor unverified; shed extent within outline estimated. No Mapillary needed.

## Stage 5 fix round (pending-rejudge)

Judge fixes applied: main block re-derived at documented 30x60 ft (9.14x18.29 m, asserted in sculpt) inside the oversize outline, remainder treated as south porch + east shed (shed set back from front, low 2.55 m walls); false front spans porch width; wagon wheels rebuilt as open spoked rings (rim segments + 12 spokes + hub, not solid discs); porch roof open slats/rafters; materials differentiated — metallic ashlar false front (wall), weathered-wood sides/rear/shed/porch (trim patched to weathered tone), green-shingle shed roof (accent), board roof with battens; third display window and invented east windows removed (one east shed door kept, evidenced photo 3); flower rounds shrunk to small cornice discs, pilasters calmed, shaped central + flanking signs, short capped front flue behind parapet. Identity reassigned-named confirmed (name/address/operating business); index footprintProblem value: `too-big`. Regression check: documented openings retained (south entry/transom + display pair, west 3 windows + bay + door, north 3 windows), heights unchanged, stages 1-3 hashes untouched.

## Judge reviews

# Independent Judge — 85000869 Atlantic City Mercantile, Atlantic City

Independent critical judge; I did not sculpt this model. Judged 2026-12-30
from cached evidence only (no new NPS fetch, no Overpass): nomination
Text/Photos in the shared Wyoming NPS cache
(`wyoming-2026-12-30/nps-cache/85000869*`, Section 7 read, photos 1/3/5
viewed — south false front, rear/east shed, SW bay view), `README.md`,
`sculpt.py`, and `render.png` (SW view).

Candidate verification: `candidate.gltf` is byte-identical to
`rounds/stage-3.gltf` (sha256
`0bc723900dee2d0348cf24dc55e16e65fa0ce820a5cf7e6f2e0f9d080d6b5c2f`);
stages 1 and 2 have distinct hashes, so the stage progression is real.

## Evidence and identity

Section 7: 1893 one-story adobe-brick mercantile, metallic siding
imprinted to imitate rusticated stone, rectangular false-front parapet
(south facade documented 18 × 30 ft), layered cornice with three
flower-round protrusions with triangular caps over three plain pilasters,
offset recessed double entry with stationary transom flanked by
multi-paned display windows, later frame porch overhang + boardwalk,
medium gable roof of board-and-batten planks with two chimneys, sides
~12 ft high × 60 ft long, north gable 12 ft at corners / 18 ft at centre
with three windows, west side three windows + bay window + door, 1960s
one-story shed-roof east addition in weathered wood with green shingles
over the older metallic siding; weathered wood also over rear/side walls.
Photos confirm the wide false front with shaped sign, open slatted porch
roof on posts, spoked wagon wheels leaning on the rail, west bay window,
long rear gable, and low east shed.

Identity / reassignment convergence, assessed honestly: the NRHP point
(-108.73047, 42.48747) is ~999 m south of the model anchor and the match
file has zero candidates, so this is not a point match at all. But the
reassignment does not rest on proximity: the accepted Overture footprint
(GERS `f3e8324b-1329-4eb2-8e27-7f2adf9ba55c`) is **named** "Atlantic City
Mercantile", sits 9 m from the listed 100 E. Main St. location
(42.496458, -108.730332), and the README's labelled web evidence shows
"Atlantic City Mercantile Inc. - 100 E Main St" renewing a liquor licence
in March 2026 — same name, same address, still operating. Name + address
+ operating business converge; I accept the building's identity as
confirmed despite the ~1 km NRHP-point error. What does **not** converge
is the outline: bbox ~18.9 × 23.3 m against a documented 30 × 60 ft
(9.1 × 18.3 m) main block. The outline evidently swallows the south porch
and the east shed, and the sculpt then inflates the main block to fill it
(model main block 12.0 m wide × 21.8 m long, ~31% / ~19% over documented),
so identity is right but the modelled body is materially too big and the
false front reads too narrow for its porch in the render, where photo 1
shows the false front spanning essentially the porch width.

footprintProblem: `reassigned-named-footprint` (single value; the
oversized outline including porch/shed is the consequence described
above, not a second footprint problem). Anchor is the footprint ring
vertex-mean, unverified.

## Scores

| Category | Score / 5 | Basis |
| --- | ---: | --- |
| Massing | 3.0 | Correct type — one-story false-front block, N–S gable to documented 18 ft, 12 ft eave, east shed, porch — but main block inflated to the oversized outline (12.0 × 21.8 m vs documented 9.1 × 18.3 m); false front too narrow relative to porch/roof, east shed walls carried to full eave height under a low shed roof. |
| Openings | 3.5 | Documented counts mostly present: offset south entry + transom + display windows, west three windows + bay + door, north three windows. But a third south display window is added beyond the flanking pair, east-addition door/windows are invented (Section 7 gives no east openings), and all positions are estimated behind the porch. |
| Features | 3.0 | Porch, boardwalk, rail, wagon wheels, layered cornice, three pilasters/flower rounds, two chimneys, bay window all attempted. Render execution hurts: wheels are solid black discs dominating the front (photo: open spoked wheels), porch roof is a solid slab (photo: open slats), flower rounds are oversized black discs on full-height trim columns, sign is a plain black rectangle vs the shaped lettered sign. |
| Materials | 3.0 | Light-grey ashlar-imprint metallic siding and dark roof are the right family, but one wall material is used everywhere: weathered-wood side/rear walls and the green-shingled east shed — explicit Section 7 facts — are not distinguished, and the board-and-batten roof reads as flat dark brown. |
| Footprint | 3.0 | Identity confirmed by name/address/operating-business convergence at 100 E. Main despite the ~1 km NRHP-point error; docked for the outline including porch + shed and inflating the main block, and the unverified anchor. Not docked further: the reassignment itself is sound. |
| **Mean** | **3.1** | |

## Verdict

**HELD — does not pass.** Ship honest with this quality recorded;
`publishable` should remain false, held reason keeping the reassigned
named footprint / oversized outline. The reassignment should not be
re-litigated as a wrong building — it is the right building modelled too
large.

Pass bar: mean ≥ 3.5, no category < 3, footprint ≥ 3. This model meets
the category floor and footprint exactly (3.0) but fails the mean:
3.1 < 3.5.

## Largest discrepancy

Scale/proportion from the outline: because the footprint includes porch
and east shed, the sculpted main block (12.0 × 21.8 m) is roughly a third
wider and a fifth longer than the documented 30 × 60 ft mercantile, so
the signature false front — the building's noteworthy feature — reads as
a narrow panel on an oversized gabled shed in the render, whereas photo 1
shows it spanning the porch. Every other error is detailing; this one
changes the building's proportions.

## Other discrepancies

- Wagon wheels: five solid black discs vs open spoked wheels leaning on
  the rail; at render scale they are the loudest element on the facade.
- Porch roof solid slab vs open slatted/pergola overhang in photos 1/5;
  porch also extends east across the shed front.
- Sign: unlettered black rectangle vs shaped "ATLANTIC CITY MERCANTILE
  INC" sign with flanking small signs; pilaster flower rounds oversized
  and black, pilasters over-emphasised as full-height trim columns.
- Materials undifferentiated: no weathered wood on sides/rear, no green
  shingles on the east shed, roof not board-and-batten.
- Invented/extra openings: third south display window; east-addition
  door + two windows with no Section 7 basis.
- Front chimney is a tall black flue dominating the false front; photo 1
  shows a short capped flue set behind the parapet.

## Fixes (in priority order)

1. Re-derive the main block from the documented 30 × 60 ft (9.1 × 18.3 m)
   inside the outline, treating the remainder as porch (south) and shed
   (east) rather than inflating the block; widen the false front to span
   the porch as in photo 1. Keep the named-footprint anchor/GERS.
2. Wagon wheels as spoked rings (torus + spokes) or remove the solid
   discs; make the porch roof slatted/open.
3. Differentiate materials: weathered wood sides/rear, green-shingle east
   shed roof, board roof tone; shrink flower rounds to cornice caps and
   calm the pilasters.
4. Remove the third display window and the invented east openings, or
   evidence them; shorten the front flue.
5. Verify anchor/orientation against 100 E. Main St., not the NRHP point.

## Regression / detail check

No stage regression found: stage 1 massing → stage 2 openings/features →
stage 3 materials is monotonic and candidate equals stage 3. Generic
detail check: over-complication in the small (solid wheel discs, black
flower discs, full-height pilaster trim, extra display window) combined
with under-differentiation in the large (single wall material, solid
porch roof) — detail added where it reads wrong, withheld where Section 7
is explicit. Silhouette (false front + long gable + porch) is recognisably
this building; its proportions are not yet.

## Re-judge (stage 5)

Independent re-judge; I did not sculpt or fix this model. Judged from the
stage-5 `render.png` (SW), additional SE/NE renders of the candidate made
in /tmp for this re-judge, `README.md`, `sculpt.py`, and cached nomination
photos 1 and 3. Candidate verification: `candidate.gltf` is byte-identical
to `rounds/stage-5.gltf` (sha256
`9bb76752c5195c9b01f44b792434e9f7590d9c5585ee3251aed9c18d24aa524d`);
stages 1–3 retain distinct hashes.

Identity: **confirmed.** The NRHP point lies ~1 km south with zero match
candidates, but the accepted footprint is named "Atlantic City Mercantile",
sits at the listed 100 E. Main St. location, and the business was operating
there in 2026 (labelled web evidence in README). Name, address, and
operating business converge on this building; the point error does not
make it a different building. What remains wrong is the outline size:
bbox ~18.9 × 23.3 m against the documented 30 × 60 ft (9.1 × 18.3 m) main
block, because the outline also swallows the south porch and east shed.

footprintProblem: `too-big`

| Category | Score / 5 |
| --- | ---: |
| Massing | 3.5 |
| Openings | 3.5 |
| Features | 4.0 |
| Materials | 3.5 |
| Footprint | 3.0 |
| **Mean** | **3.5** |

Verdict: **PASS.** Pass bar: mean ≥ 3.5, no category < 3, footprint ≥ 3.
This meets all three exactly at the mean and footprint: mean 3.5, lowest
category 3.0 (Footprint). Ship with the too-big outline and unverified
anchor recorded; passing is not a claim that the outline is right.

## Largest remaining discrepancy

The east shed. The main block is now the documented size, but the whole
outline remainder east of it is modelled as one low shed roughly as wide
as the main block, with blank weathered walls and a single large dark
green roof plane that dominates the SE/NE renders. Photo 3 shows a much
more modest lean-to against the east wall with a white door. The shed may
have grown since 1984 — the outline evidently includes something there —
but its extent is estimated, not evidenced, and as rendered it reads as a
warehouse annex rather than the documented 1960s shed addition. Secondary:
the shaped signs are unlettered dark shapes, and the east shed door renders
dark where photo 3 shows it white.

Improved / regressed per fix:
- Fix 1 (main block re-derived at documented 30 × 60 ft inside the
  outline, false front spanning the porch): **improved, substantially.**
  `sculpt.py` asserts 9.14 × 18.29 m; the SW render now shows the long
  gabled block and a false front spanning the porch width as in photo 1,
  instead of a narrow panel on an inflated block. Docked only for the
  oversized blank shed the remainder became (above).
- Fix 2 (spoked wagon wheels, slatted porch roof): **improved.** Five open
  spoked wheels (rim, 12 spokes, hub) lean on the rail and the porch roof
  is open slats/rafters, both reading correctly against photo 1; the solid
  black discs and slab roof are gone.
- Fix 3 (material differentiation, calmed pilasters/flower rounds):
  **improved.** Light metallic false front, weathered-wood sides/rear/
  shed/porch, green-shingle shed roof, and board roof with battens now
  read as distinct materials; flower rounds are small pale cornice rings
  and pilasters no longer dominate. Ashlar imprint and battens remain
  faint at render scale.
- Fix 4 (third display window and invented east openings removed, front
  flue shortened): **improved.** South front is entry plus the flanking
  display pair only; east side keeps one evidenced shed door and no
  invented windows; the front flue is a short capped pipe behind the
  parapet as in photo 1, though still dark. Documented counts retained:
  west three windows + bay + door, north three windows. The entry transom
  does not read as a separate element.
- Fix 5 (verify anchor/orientation against 100 E. Main St.): **not done.**
  Anchor remains the footprint ring vertex-mean, unverified; identity is
  confirmed by name/address, but exact placement within the too-big
  outline is still estimated. Neither improved nor regressed.
- No fix regressed openings, heights (12 ft eave / 18 ft false front), or
  the stage progression.

Regression / detail check: no regression from stage 3; candidate equals
stage 5 and stages 1–3 are preserved. Detail check: the earlier
over-complication (solid wheel discs, black flower discs, full-height
pilaster trim, extra display window) is removed and regular windows are
not over-complicated; signature detail (spoked wheels, slatted porch,
shaped signs, bay window) now reads at render scale. Remaining detail
risk is under-evidence, not over-complication: shed extent, sign
lettering, and anchor placement.

Next fixes:
1. Evidence the east shed's current extent (aerial/current photo) and
   shrink or articulate it toward the photo-3 lean-to if the outline
   remainder is not all shed; make its door white as photographed.
2. Verify anchor/orientation at 100 E. Main St. so the documented main
   block sits correctly inside the too-big outline.
3. Letter or lighten the shaped signs so they read as signs, not dark
   blobs, and make the entry transom distinct.
