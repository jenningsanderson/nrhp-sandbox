---
nrhp_ref: '76001947'
name: Libby Lodge
state: wyoming
county: Albany
city: Centennial
address: NW of Centennial on WY 130 (Snowy Range Lodge)
gers_id: e8c43692-6a51-417d-b260-ab05e03a2252
status: held
footprint_problem: none
lon: -106.1727568
lat: 41.3222563
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001947.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001947.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001947
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.1727568
  lat: 41.3222563
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (wyoming-matches.json sole candidate)
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000009000000095a3794108b5ac031e24c5d43a944400f5c8a50118b5ac08d2551d43ea944400b7db08c0d8b5ac0c91528733da944402f6d382c0d8b5ac0f3f631303ca94440f488d1730b8b5ac0c3e226593da9444059c16f430c8b5ac02788ba0f40a94440e6e214c20f8b5ac07924b95741a9444099a48d7e0f8b5ac0d854ccf742a94440095a3794108b5ac031e24c5d43a94440
  bbox:
  - -106.1729318
  - 41.3221493
  - -106.172574
  - 41.3223683
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues
---

# 76001947 - Libby Lodge

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf`
beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 5 (stage-3 sha was 00b648d6e579ca40f4c5c9c567fccb7af81c1f307124d53bce438848b5610097). Rendered with `pipeline/manual/render_fit.py`
(`render.png`, SE view) and visually compared with the nomination
photos; texture carries the wall colour (no near-white texture wash).
No generic generator, no photo textures, no Mapillary. Index/county
README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**,
publishable false. Nomination Text+Photos fetched cache-first sequentially
from NPS pdfhost (200s, no 429) to the shared Wyoming NPS cache.

## Evidence (nomination Section 7 read; photos viewed)

Snowy Range Lodge in the Medicine Bow NF Centennial Ranger District, 8,700 ft, south of Dugway Road / north of Libby Creek, Lake Rosemary at the west wall. Two-to-three-story log structure, basic rectangle with the southeast face at an oblique angle to the E-W central portion; short leg north ~20 ft from the NW corner, three smaller one-story additions (two north, one west); full three-story cobblestone chimney on the east face like a massive pilaster/buttress; log porch along south + southeast faces, second porch from the second story of the SE face; main entrance south to lobby/dining, kitchen/washroom/storeroom in the NW leg, 15 dormitory rooms + suite on the second floor, third floor on the SE portion. Photos: dark horizontal logs, white corner boards/window trim, steep gable roof with south dormer, two-level rustic log porch, stone base; pond/west view shows gable end + lower west wing.

## Match decision / footprintProblem evidence

Sole candidate e8c43692-6a51-417d-b260-ab05e03a2252 v2 named 'Snowy Range Lodge' (score 34.0, 6.0 m, 326.1 m2, height 4.44 m). The outline's oblique SE face + NW leg match the Section 7 form. Identity/form firm; footprintProblem: `none` (single value). Anchor is the footprint ring vertex-mean, unverified; never the NRHP point.

## Stages

1 Massing: 2-3 story log main block, E-W gable roof, oblique SE prism portion with hip roof, NW leg, one-story west + north additions, east cobblestone chimney, stovepipe. 2 Openings/features: regular sash both floors (south/north/west/SE oblique), south main door, gable window, south dormer, two-level south log porch (decks, posts, rails, shed roof, steps) + SE upper porch return. 3 Materials: horizontal log-course bands, white corner boards, stone foundation, cobblestone chimney coursing, eave band; clapboard texture carries the dark log wall colour.

## Palette / heights

Dark brown logs, dark shingle roof, cream trim/corner boards, stone chimney/foundation. Eave 6.4 m, ridge 9.4 m photo-estimated for 2-3 stories (Overture height 4.44 m is a low ML estimate).

## Gaps

SE porch deck reads as a solid wedge in render; exact addition footprints/window rhythm generic-regular; interior dormitory plan not modelled; deterioration noted in nomination not modelled. No Mapillary needed.

## Stage 5 fix (2026-12-30, HELD 3.10) — PENDING RE-JUDGE

Per JUDGE fixes: (1) SE solid wedge removed — the capped porch prism is
replaced by an open two-level porch strip (thin decks, posts, rails both
levels, shed roof) along the oblique face, and the SE prism is raised to
7.6 m so its third floor + windows on SE/S faces read; (2) east chimney
rebuilt massive and battered in three tapering tiers, cobblestone
grey-brown with light mortar coursing, full three stories to 10.15 m cap;
(3) white corner boards widened on main/SE-prism/addition corners, white
floor bands on SE/S faces, larger sash, log/stone tones lightened so trim
reads; (4) NW leg kept, second one-story north addition added (two north
+ one west per Section 7), south dormer enlarged to photo proportion.
FOOTPRINTS/anchor unchanged, footprintProblem none.
`candidate.gltf` == `rounds/stage-5.gltf`; stages 1-3 retained untouched.
Render viewed (SE): oblique face, open SE porch and chimney all read.
Status: **PENDING RE-JUDGE**, publishable false.

Stage-5 candidate sha256 `9bfa8bf6c480efe83fcb3296530c17ee900ec7f1412b69c59f1f6fddf8330fe9`.

## Judge reviews

# JUDGE — 76001947 Libby Lodge

Independent judge (did not sculpt), 2026-12-30, stage 3. Evidence: README
nomination Section 7 summary + photo description, render.png viewed,
candidate bounds checked. candidate.gltf == rounds/stage-3.gltf
(md5 61cfc1dd590afd847443a23d923acd8f, verified). Pass bar: mean >= 3.5,
no category < 3, footprint fit >= 3. Ship-everything: HELD = below bar /
iterate, not withheld.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.0 | 3.0 | 3.0 | 3.0 | 3.5 | 3.10 | **HELD** |

## Identity / footprintProblem

Identity firm: sole candidate e8c43692-6a51-417d-b260-ab05e03a2252 named
'Snowy Range Lodge'; outline's oblique SE face + NW leg match Section 7.
footprintProblem: `none` confirmed. Anchor = footprint ring vertex-mean,
unverified.

## Evidence summary

Two-to-three-story log lodge: basic rectangle with SE face at an oblique
angle to the E-W central portion, short leg north ~20 ft from NW corner,
three smaller one-story additions (two north, one west), full three-story
cobblestone chimney on east face like a massive pilaster/buttress, log
porch along south + southeast faces with second porch from second story
of SE face, main entrance south, third floor on SE portion. Photos: dark
horizontal logs, white corner boards/window trim, steep gable roof with
south dormer, two-level rustic log porch, stone base.

## Largest remaining discrepancy

The defining oblique SE portion does not read: its porch deck renders as
a solid dark wedge filling the SE corner, swallowing the second-story SE
porch and the oblique wall behind it, so the building reads as a plain
rectangular log block with a two-level south porch. The east chimney is a
pale banded box, not a massive cobblestone pilaster/buttress, and the
white corner boards/trim that lighten the photos are barely visible.

## Specific fixes (next round, in order)

1. Rebuild SE portion as an oblique-walled prism with open two-level
   porch (deck, posts, rails) — no solid wedge; show third floor there.
2. Make east chimney massive, battered/pilaster-like, cobblestone-toned
   with coursing, full three stories.
3. Strengthen white corner boards and window trim; regularise sash
   rhythm both floors on south/north/west/SE faces.
4. Make NW leg and the three one-story additions legible in massing;
   enlarge south dormer to photo proportion.

## Re-judge (stage 5)

Independent re-judge (did not sculpt), 2026-12-31. Evidence: README
nomination Section 7 summary + photo description and stage-5 fix note,
render.png viewed (SE), candidate bounds checked (span
31.38 x 23.39 m, height 10.15 m at chimney cap). candidate.gltf ==
rounds/stage-5.gltf (md5 b031732687d00948c22b68c558e18c2b, verified
byte-identical). Pass bar: mean >= 3.5, no category < 3, footprint
fit >= 3. Ship-everything: verdict is quality only, HELD = below bar /
iterate, not withheld.

### Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.5 | 3.5 | 3.0 | 3.5 | 3.40 | **HELD** |

### Identity / footprintProblem

Identity firm: sole candidate e8c43692-6a51-417d-b260-ab05e03a2252
named 'Snowy Range Lodge'; outline's oblique SE face + NW leg match
Section 7. footprintProblem: `none` (single allowed value). Anchor =
footprint ring vertex-mean, unverified, never the NRHP point.

### Evidence summary

Two-to-three-story log lodge: basic rectangle with SE face at an
oblique angle to the E-W central portion, short leg north ~20 ft from
NW corner, three smaller one-story additions (two north, one west),
full three-story cobblestone chimney on east face like a massive
pilaster/buttress, log porch along south + southeast faces with
second porch from second story of SE face, main entrance south,
third floor on SE portion. Photos: dark horizontal logs, white
corner boards/window trim, steep gable roof with south dormer,
two-level rustic log porch, stone base.

### Largest remaining discrepancy

Materials/color: roof, log walls, porch roofs/posts and chimney
tiers all render in near-identical browns, so the broad roof slab
merges with the walls and the white corner boards/window trim that
lighten the photos remain barely visible (one prominent corner board
aside). The chimney is now massive and battered but reads as a
regularly banded stack rather than cobblestone. Composition is right;
tonal separation is not yet at photo level.

### Specific fixes (next round, in order)

1. Separate roof tone from log walls (weathered shingle grey-brown
   vs darker logs) and lighten/strengthen white corner boards,
   window trim and floor bands on all faces.
2. Break the chimney's regular banding into cobblestone-scale
   variation while keeping its battered three-tier mass.
3. Enlarge the south dormer further toward photo proportion; it
   still reads small against the roof plane.

### Regression check

No regression; stage-3 fixes 1, 2 and 4 landed. The SE solid wedge
is gone — open two-level porch strip (decks, posts, rails) along the
oblique face, SE prism raised so its third floor reads; east chimney
rebuilt massive/battered to 10.15 m; NW leg kept, second north
addition added. Fix 3 (white trim) only partially landed, which is
the remaining gap above. Footprint/anchor unchanged, stages 1-3
retained.
