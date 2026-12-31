---
nrhp_ref: '01000270'
name: Bishop House
state: wyoming
county: Natrona
city: Casper
address: 818 E. Second St.
gers_id: 923d9fec-33f3-4d72-a0be-4af44a0c970e
status: finished
held_reason: null
footprint_problem: too-big
footprint_evidence: wyoming-matches.json had no candidates and its NRHP point (-106.307885,
  42.488375) sits ~40 km south of Casper; named 'Bishop House' footprint found in
  local Overture extract overture-wy-00039.json at the 818 E. Second St. position
  (residential/house, OSM+Microsoft ML), but its main rectangle is 12.9x16.5 m against
  the documented 36 ft (11.0 m) square plus porch/rear appendage, so porch and appendage
  appear merged into an oversize outline
lon: -106.3146745
lat: 42.8490552
eave_height_m: 7.0
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000270.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000270.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000270
sculpt: sculpt.py
anchor:
  lon: -106.3146745
  lat: 42.8490552
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (local extract overture-wy-00039.json)
  version: 2
  wkb: 01030000000100000009000000412c9b3924945ac02a5206b3ae6c4540d5e8d50025945ac07d5061b6ae6c45403a24100a25945ac0c1f572e9a96c454071885d8022945ac0323b8bdea96c45400c4d237722945ac0ca1bbb9fae6c454006a458c922945ac0f49a68a1ae6c45407d0569c622945ac0a69bc420b06c4540b88dab3624945ac04d987a27b06c4540412c9b3924945ac02a5206b3ae6c4540
  bbox:
  - -106.3147736
  - 42.8489304
  - -106.3145905
  - 42.8491325
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 4.0
  - 3.5
  - 4.0
  - 3.0
  footprint_fit: 3.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000270 - Bishop House

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SE view) and visually compared with the nomination south-front photo. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched to shared Wyoming NPS cache 2026-12-30; Section 7 continuation read, photos viewed (1998: south front with "818" on a porch column, east side, north/rear appendage with bulkhead cellar door, non-contributing two-car garage, streetscape). 1907 two-and-one-half-story brick Four Square with Colonial Revival details, documented 36 feet square with a rectangular appendage on the rear (north), steeply pitched hipped shingle roof, iron widow's walk at the top, centered south attic dormer. Full-width south porch and upper balcony on four tapered Roman Tuscan columns and two pilasters, matching wood railings with dentil molding, concrete steps centered, porch deck/foundation replaced in concrete in the 1950s. Centered entry with Palladian-influenced pediment, sidelights, beveled leaded-glass transom, radiating voussoirs and triple keystones, flanking double-hung windows with leaded transoms; white-painted trim and keystones; common-bond brick, concrete foundation. Second story repeats the pattern with a French door to the balcony over the entry. East side three first-story and two second-story windows; west near-mirror; one-story northeast kitchen/sun-porch appendage (glass-enclosed, column detail repeated), rear door; north elevation fewer/smaller windows plus bulkhead cellar door. Sixteen windows total with lug sills.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[01000270] had **no candidates**; its NRHP point (-106.307885, 42.488375) is ~40 km south of Casper and apparently corrupt (latitude digits), so it was not used. Searching the local Overture extracts (`overture-wy-*.json`) found exactly one named "Bishop House" footprint, 923d9fec-33f3-4d72-a0be-4af44a0c970e v2 (OpenStreetMap + Microsoft ML Buildings, residential/house, height 5.48 m), at (-106.31468, 42.84903) — the 818 E. Second St. position east of downtown, consistent with the nomination's Capitol Hill Addition / Second Street description. Its outline is a 12.9x16.5 m main rectangle with a north appendage notch (7.2x5.2 m), against the documented 11.0 m square house plus south porch and rear appendage: identity is firm by name/address, but the outline is merged/oversize, hence footprintProblem: `too-big` (single value). The model subdivides the footprint into south porch strip, main block, and north appendage rather than sculpting the full rectangle as house mass. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: main-block prism, hipped roof, one-story rear appendage with hip roof, concrete porch deck and balcony slab. 2 Openings/features: south entry/sidelights/transom, flanking and second-story windows, French door, east 3+2 and west mirror windows, north small windows, appendage kitchen/sun-porch glazing and rear door, four Tuscan columns + pilasters, steps, porch/balcony railings and posts, three-light south dormer, two chimneys, railed iron widow's walk, bulkhead cellar door. 3 Materials: white eave cornice, concrete foundations, appendage cornice, south keystone ticks both floors, entry pediment band, column capitals/bases. Render (SE) viewed: porch/balcony rhythm, dormer, hip roof and widow's walk read against the south-front photo; the renderer's texture-average wash makes the dark red brick read grey (glTF baseColorFactor is the brick tone).

## Palette / heights

Dark red common-bond brick, near-black shingle roof, white trim/columns/railings, dark sash. Heights photo-estimated: eave 7.0 m, hip ridge 10.2 m, widow's walk 10.6 m (Overture height 5.48 m reads as eave-ish and low for 2.5 stories).

## Gaps / unmodelled complex members

Leaded-glass pattern, egg-and-dart/dentil molding detail and lug sills not modelled; column taper approximated by plain cylinders; non-contributing garage (NE corner of lot, outside footprint) not modelled; interior out of scope. Footprint oversize is the main caveat — a tighter house-only outline would shrink the main block toward the documented 36 ft square. No Mapillary needed; NPS photos were sufficient.

## Stage 5 (judge fix, 2026-12-30; HELD mean 3.1, pending independent re-judge)

Implemented the judge's fixes: main block shrunk from 12.9x13.9 m to the
documented 11.0x11.0 m (36 ft) square inside the too-big footprint, centred
on the old centreline, south wall 1.0 m north of the stage-3 wall so the
south porch strip is kept, rear appendage kept on its footprint
north/east/west edges and extended south to meet the shrunk north wall;
south/east/west openings, dormer and widow's walk re-spaced to the square.
Brick texture now carries the dark-red wall colour directly (no near-white
texture wash), so brick and chimneys read dark red in `render.png` (SE view,
re-rendered and viewed); trim/columns/railings/keystones whitened to
white-painted trim. Entry strengthened: pediment entablature + triangular
cap, sidelight frames, transom head band, larger triple keystone/voussoir
ticks on both south floors, lug sills south and sides. Four Tuscan columns
now genuinely tapered (stacked segments narrowing upward); dormer narrowed
with a hipped cap integrated into the main hip; railed widow's walk kept.
`sculpt.py` is standalone/no-arg, embeds FOOTPRINTS (gersId/version/outline),
anchor = footprint ring vertex-mean, writes `candidate.gltf` beside itself
and copies it byte-identical to `rounds/stage-5.gltf`; stages 1-3 unchanged.
footprintProblem remains the single value `too-big`. Remaining uncertainty:
identity is firm (named footprint at 818 E. Second St.); the exact inset of
the 11.0 m square within the oversize outline, porch depth, and appendage
depth are inferred, not surveyed; leaded-glass pattern and dentil/egg-and-dart
detail remain unmodelled. JUDGE.md not edited.

## Judge reviews

# Judge — 01000270 Bishop House (stage 3)

Independent judge, not the sculptor. Evidence: cached NPS nomination Text/Photos
(Section 7 + photo sheet: south front with "818" column, east side, north/rear
appendage with bulkhead, non-contributing garage, streetscape), README,
sculpt.py, and render.png (SE view). No Overpass used.

Identity: CORRECT — exactly one Overture footprint named "Bishop House"
(GERS 923d9fec-33f3-4d72-a0be-4af44a0c970e) at the 818 E. Second St. position;
the corrupt NRHP point ~40 km south was rightly not used. Anchor is the
footprint ring vertex-mean, unverified.

footprintProblem: too-big

Verified candidate.gltf is byte-identical to rounds/stage-3.gltf
(sha256 1302fda4602e75539e789b346b1f90623e7b0532954cbec239c2f5b73efb41d4).

| Category | Score /5 |
|---|---:|
| Massing | 3.0 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.0 |
| Footprint | 2.5 |
| **Mean** | **3.1** |

Verdict: HELD

Pass-bar assessment: mean 3.1 < 3.5, Footprint 2.5 < 3, so the pass bar
(mean >= 3.5, no category < 3, footprint >= 3) is not met. Ship honest:
held for footprint fit, not identity.

## Largest discrepancy

The main block is still sculpted oversize from the merged outline: about
12.9 x 13.9 m against the documented 36 ft (11.0 m) square — roughly half
again the documented floor area — so the Four Square reads broad and
low-slung rather than compact and tall, and the porch/balcony span, dormer
and window spacing all inherit that stretch. Subdividing porch strip and
rear appendage out of the 12.9 x 16.5 m rectangle was the right move, but
the house mass itself was never shrunk toward the documented square.

Other discrepancies: dark red common-bond brick reads flat grey in the
render (glTF baseColorFactor is the brick tone, but the texture wash kills
it, and the chimneys wash grey with it); trim reads cream rather than the
white-painted trim/keystones in the photos; entry pediment, sidelights,
leaded transom and triple keystones are token ticks, not the Palladian
composition documented; columns are plain untapered cylinders; dormer cap
is a flat slab where the photo dormer sits more integrated into the hip;
leaded-glass pattern, dentil molding and lug sills absent (acknowledged).

## Fixes

1. Shrink the main block toward the documented 11.0 m square inside the
   too-big footprint (keep porch strip south and appendage north), and
   re-space south/east/west openings, dormer and widow's walk to match.
2. Make the brick read dark red in render (texture/factor balance), give
   chimneys brick tone, and whiten trim/columns/railings/keystones.
3. Strengthen the centered entry: pediment, sidelights, transom band and
   keystone/voussoir ticks legible at render scale on both south floors.
4. Taper the four Tuscan columns and integrate the dormer cap with the
   hipped roof; keep the railed widow's walk (correctly a railing, not a
   spire/cupola).

Regression/detail check: stage 3 adds only trim bands, keystone ticks,
pediment band and column capitals/bases over stage 2 — no silhouette
regression. Window rhythm is regular and evidence-based (south flanking
pair + French door, east 3+2, west near-mirror, sparse north); no invented
dormers or over-complicated regular windows; widow's walk, dormer, porch
and balcony silhouettes match the south-front photo in kind, if stretched
in span.

## Re-judge (stage 5)

Independent re-judge, not the sculptor; did not sculpt or fix. Evidence:
README stage-5 note and Section 7 summary (1907 two-and-one-half-story brick
Four Square, documented 36 ft square plus rear appendage, hipped roof, iron
widow's walk, centred south dormer, full-width south porch/upper balcony on
four tapered Roman Tuscan columns, centred Palladian entry with sidelights/
leaded transom/triple keystones, east 3+2 windows, west near-mirror,
one-story northeast appendage), `sculpt.py` stage-5 geometry, `render.png`
(SE view, viewed), and prior stage-3 judge (HELD, mean 3.1). No Overpass
used. Verified `candidate.gltf` is byte-identical to `rounds/stage-5.gltf`
(sha256 fa9123e5f86decd69158e06a9f26f501e3b1ccd35516d169d11518a763a0ffb8).

Identity: CORRECT — the single Overture footprint named "Bishop House"
(GERS 923d9fec-33f3-4d72-a0be-4af44a0c970e) at the 818 E. Second St.
position; the corrupt NRHP point ~40 km south was rightly not used. Anchor
is the footprint ring vertex-mean, unverified.

footprintProblem: `too-big` (single allowed value; the 12.9x16.5 m outline
merges porch/appendage into an oversize rectangle against the documented
11.0 m square). Stage 5 now sculpts the main block at the documented
11.0x11.0 m inside that outline, porch strip kept south and appendage kept
north, so footprint fit rises to the bar despite the inferred inset.

| Category | Score /5 |
|---|---:|
| Massing | 3.5 |
| Openings | 4.0 |
| Features | 3.5 |
| Materials | 4.0 |
| Footprint | 3.0 |
| **Mean** | **3.6** |

Verdict: PASS — pass-bar assessment: mean 3.6 >= 3.5, no category < 3,
footprint 3.0 >= 3, so the pass bar (mean >= 3.5, no category < 3,
footprint >= 3) is met. Ship-everything: ships as a passing model with the
too-big footprint and inferred inset honestly noted, not withheld.

## Largest remaining discrepancy

The porch/balcony assembly still reads heavy: the deep porch strip inherited
from the merged outline gives a thick white balcony slab and a porch depth
that is inferred, not documented, and the strengthened entry pediment/
sidelights/transom sit largely in its shadow in the SE render. Secondary:
the dormer remains a boxy projection rather than fully integrated into the
hip, the rear appendage depth was extended to meet the shrunk north wall
(inferred), and leaded-glass pattern plus dentil/egg-and-dart detail remain
unmodelled (acknowledged). None of these breaks identity or silhouette.

Regression check: stage 3 -> 5 compared via README/sculpt.py/render. The
shrink to the 11.0 m square, re-spaced south/east/west openings, dormer and
widow's walk, genuinely tapered columns, hipped dormer cap, dark-red brick
(now reading red, chimneys included) and whitened trim are all present; no
massing regression, no invented dormers, regular sash stay regular, and the
widow's walk remains a railing, not a spire/cupola. Stage-5 detail
(pediment cap, keystone/voussoir ticks, lug sills) adds legibility without
over-complicating the regular windows.
