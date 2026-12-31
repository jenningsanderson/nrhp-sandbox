---
nrhp_ref: '89001068'
name: Brooklyn Lodge
state: wyoming
county: Albany
city: Centennial
address: WY 130, 7.5 mi. W of Centennial
gers_id: e0e0a7bf-22f2-439c-b237-09cddbd2e027
status: held
held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-big
footprint_evidence: wyoming-matches.json top candidate e0e0a7bf named 'Brooklyn Lake
  Lodge', 28.0 m from NRHP point, 304.4 m2, score 33.2 (Overture 2026-12-16.0, OpenStreetMap),
  identity firm by name; but outline 23.0x20.7 m / 304 m2 against documented L of
  two 20x40 ft (6.1x12.2 m) wings (~112 m2 + porch/kitchen), so model follows outline
  L extent with ~6.5 m wing widths and porch recessed inside the L. footprintProblem
  too-big (single value)
lon: -106.23341828
lat: 41.35557302
eave_height_m: 2.9
total_height_m: 5.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001068.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001068.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001068
sculpt: sculpt.py
anchor:
  lon: -106.23341828
  lat: 41.35557302
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0 (wyoming-matches.json candidate 1)
  version: 1
  wkb: 0103000000010000000b0000009270c6d5ed8e5ac0c9e369f981ad44404b6540aced8e5ac09867caf385ad4440979af342f08e5ac00909073186ad4440c735994cf08e5ac057c0f34185ad44407eae111cf28e5ac0fdeabb6c85ad4440a844c82ff28e5ac0e01f008283ad444025975a4af18e5ac0586a076d83ad444031e6536cf18e5ac0ee073c3080ad44408b4bfa20f08e5ac06b57321180ad44406dd62a0bf08e5ac0d5496c2d82ad44409270c6d5ed8e5ac0c9e369f981ad4440
  bbox:
  - -106.2335319
  - 41.3554708
  - -106.2332564
  - 41.3556577
publishable: false
quality:
  verdict: HELD
  score: 3.1
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.0
  - 3.0
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.1, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 89001068 - Brooklyn Lodge

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; `rounds/stage-1..3.gltf` retained untouched, `candidate.gltf` equals stage 5, hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING RE-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos from shared Wyoming NPS cache 2026-12-30 (already cached; no new NPS fetch, no 429); Section 7 continuation read, photo sheet viewed. 1922-23 log lodge: two wings in L plan, wooden porch along both axes inside the L (shed roofs, posts, decks), cross gables with asphalt shingles, exterior native-stone chimneys north and west, square-cut corner logs, grout chinking bands, horizontally sliding windows with fold-up shutters, dining/lobby end-wall windows, 1947 NW kitchen block with tar-paper courses, stone foundation skirt. Stage 1 L massing/cross gables/porch/chimneys, stage 2 sliding windows and entries, stage 3 chinking/corner logs/shutters/skirt/kitchen skin. Render SE (inside-L) view compared with nomination S+E porch photos; L, porch and chimney placement match, wing lengths follow the oversize outline (see footprint evidence).

## Footprint

wyoming-matches.json top candidate e0e0a7bf named 'Brooklyn Lake Lodge', 28.0 m from NRHP point, 304.4 m2, score 33.2 (Overture 2026-12-16.0, OpenStreetMap), identity firm by name; but outline 23.0x20.7 m / 304 m2 against documented L of two 20x40 ft (6.1x12.2 m) wings (~112 m2 + porch/kitchen), so model follows outline L extent with ~6.5 m wing widths and porch recessed inside the L. footprintProblem too-big (single value). Anchor is the footprint ring vertex-mean (sculpt origin), never the NRHP point; FOOTPRINTS/WKB embedded in `sculpt.py`.

## Stage 5 fix (HELD 2.70) — PENDING RE-JUDGE

Per JUDGE fixes: (1) rebuilt to the documented plan inside the too-big
outline — two 20x40 ft (6.1x12.2 m) log wings overlapping at the NW
corner (dining E-W, lobby N-S), porch inside the L, 1947 kitchen in the
NW corner; NW corner/north/west walls kept on the outline, east end
inset ~6.8 m and south end inset ~7.9 m from the outline tips — the
inset is documented here rather than stretching the lodge to fill the
outline (footprintProblem remains `too-big`); (2) cross gables lowered
to ridge 4.55 m with visible eaves, porch shed roofs distinct (lower
slope, trim fascia, posts) from the weathered-asphalt main roofs, which
are separated in tone from the log walls (clapboard texture carries WALL
colour); (3) both chimneys rebuilt as massive battered native-stone
stacks (stone roof-mat, trim coursing, caps/flues) on north and west
elevations; (4) sliding four-pane windows in plain surrounds with
fold-up shutters below the sills in log tone (not pale slabs),
horizontal log/chink coursing on all walls, square corner logs in log
tone, stacked-rock foundation skirt; re-rendered SE inside-L
(`render.png`) and checked north/rear and west views against the
nomination photos. FOOTPRINTS/anchor unchanged. `candidate.gltf` ==
`rounds/stage-5.gltf`; stages 1-3 retained untouched. Status:
**PENDING RE-JUDGE**, publishable false. JUDGE.md not edited.

## Judge reviews

# JUDGE — 89001068 Brooklyn Lodge (Albany County, WY)

Independent judge (did not sculpt), stage 3, 2026-12-30. Evidence:
nomination Section 7 text and Photos viewed from NPS cache
(`89001068-Text.pdf` / `89001068-Photos.pdf`, south+east porch
elevations, rear kitchen addition, west/rear and north stone
chimneys), `render.png`, README and `sculpt.py` inspected for
hidden elevations. No sculpt/README edits; only this JUDGE.md
written. Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything: HELD = below bar / iterate, not withheld.

Hash verified: `candidate.gltf` = `rounds/stage-3.gltf`,
sha256 `f77d7e5147be9ba02a993b3b1a18b4bd4188bdc0435c22043e3b1eed39ac465f`.

## Scores (0-5)

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 2.5 | 3.0 | 2.5 | 3.0 | 2.5 | 2.70 | **HELD** |

## Identity / footprintProblem

Identity firm by name: candidate `e0e0a7bf-22f2-439c-b237-09cddbd2e027`
named "Brooklyn Lake Lodge", 28.0 m from NRHP point, 304.4 m2,
score 33.2 (Overture 2026-12-16.0, OpenStreetMap).
footprintProblem: `too-big` — outline 23.0x20.7 m / 304 m2 against
the documented L of two 20x40 ft (6.1x12.2 m) wings (~112 m2 plus
porch/kitchen). Unlike a documented-plan-inside-outline treatment,
this model follows the outline extent: the dining wing is modelled
~18.5 m long and the lobby wing ~13.5 m, so the building on the map
is substantially larger than the documented lodge. Anchor
ring-vertex-mean, unverified.

## Evidence summary

Section 7: 1922-23 log lodge, two wings each 20x40 ft in an L plan,
wooden porch along both axes inside the L (shed roofs, posts,
decks), cross gables with weathered asphalt shingles, exterior
native-stone chimneys on north and west elevations, square-cut
vertical corner logs, grout chinking, horizontally sliding
four-pane windows with fold-up exterior shutters symmetrically
placed either side of doors/fireplace, similar end-wall windows
east and south, 1947 NW kitchen block with tar-paper walls and
asphalt-shingle roof, log-pier/stacked-rock foundation. Render
(inside-L) shows the L, porch decks/posts and both chimneys.

## Largest remaining discrepancy

Scale and roof dominance: because the model follows the oversize
outline, the wings — dining especially — are far longer than the
documented 40 ft, and the cross-gable roofs render as two huge
dark slabs that swallow the porch shed roofs and the sliding
windows beneath them. The porch windows read mainly as pale
horizontal shutter slabs, and both native-stone chimneys are plain
light rectangular stacks with caps, not the massive battered stone
chimneys of the photos. Log construction is carried only by thin
chink lines on the end walls; corner logs read as pale pillars.

## Specific fixes (next round, in order)

1. Rebuild to the documented plan inside the outline: two 6.1x12.2 m
   wings, porch inside the L, kitchen in the NW corner; document
   the inset from the too-big GERS outline rather than stretching
   the lodge to fill it. This is the footprint/massing fix.
2. Lower/separate the roof read: cross gables at photo pitch with
   visible eaves, porch shed roofs distinct from the main roofs,
   weathered asphalt tone separated from log walls.
3. Rebuild both chimneys as massive native-stone stacks (battered
   base, stone tone/coursing) at the north and west elevations.
4. Make sliding four-pane windows legible in plain surrounds with
   fold-up shutters below the sills (not pale slabs), horizontal
   log/chink coursing on all walls, square corner logs in log tone,
   stacked-rock foundation skirt; re-render from the south+east
   porch and north/rear photo viewpoints.

## Re-judge stage5 (independent, 2026-12-31)

Candidate identity verified first: `candidate.gltf` == `rounds/stage-5.gltf`,
sha256 `018377ccf695ac5ec572f31ab7579b945c72dd732280d4a9c557dfd3d26a996a`
(stage-3 hash in the original judge above is superseded). Evidence:
stage-3 JUDGE/README nomination Section 7 + photo summary, stage-5
README fix record, `render.png` (SE, inside-L) viewed, and
`sculpt.py`/glTF audit (clean `build5`, not additive: dining wing
12.2x6.1 m, lobby wing 6.1x12.2 m, ridge 4.55 m, chimneys to 5.3 m;
overall bbox 16.82 x 5.3 x 13.72 m incl. NW kitchen/chimneys/roof
overhangs, down from 23.25 x 21.45 m at stage 3). No new NPS fetch;
no Overpass. Only this JUDGE.md appended.

Identity firm by name: GERS `e0e0a7bf-22f2-439c-b237-09cddbd2e027`
named "Brooklyn Lake Lodge", 28.0 m from NRHP point, 304.4 m2.
footprintProblem: `too-big` (single value) — outline 23.0x20.7 m /
304 m2 vs documented L of two 20x40 ft (6.1x12.2 m) wings. Stage 5
now builds the documented plan inside the outline (NW corner/north/
west walls kept, east end inset ~6.8 m, south end inset ~7.9 m,
inset documented rather than stretching to fill).

| Massing/roof | Openings/bays | Features | Materials/color | Footprint fit | Mean | Verdict |
|---|---|---|---|---|---|---|
| 3.5 | 3.0 | 3.0 | 3.0 | 3.0 | 3.10 | **HELD** |

Bar: mean >= 3.5, no category < 3, footprint fit >= 3 — footprint now
meets the bar, mean does not. Ship-everything: HELD = below bar /
iterate, not withheld.

Stage-5 fixes verified: documented wing scale/plan (the stage-3
footprint/massing fault) is fixed; cross gables lowered to 4.55 m
ridge with eaves, porch shed roofs/posts/decks inside the L, battered
stepped chimneys with caps/flues and trim coursing in geometry on
north/west, sliding windows with fold-up shutters below sills in log
tone, chink bands on all walls, corner logs, stacked-rock skirt.

Largest remaining discrepancy: in the render the cross-gable and porch
roofs still merge into two dominant dark slabs that swallow the porch
elevations — porch sliding windows/shutters and doors are barely
legible under them, and both chimneys read as plain dark-grey
rectangular stacks with pale caps, not massive battered native stone
(the batter/coursing does not read at this scale/tone). Log walls are
very dark against a close grey-brown roof, so material separation
remains weak despite the chink lines.

Regression check: no regression in plan/openings vs stage 3 — the
shrink to documented wings is the intended correction, end-wall and
north/west windows retained either side of the chimneys; the NW
kitchen block is now proportionally prominent in overall extent.
Next round: lighten/separate weathered-asphalt roof from log walls,
raise porch-window/shutter contrast, and give chimneys a stone tone
with visible batter/coursing from the SE and north/west viewpoints.
