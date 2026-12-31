---
nrhp_ref: '94000043'
name: North Casper Clubhouse
state: wyoming
county: Natrona
city: Casper
address: 1002 E. L St.
gers_id: 2c715474-0ab8-4b8a-8b01-2533f69b0faa
status: held
footprint_problem: wrong-shape
lon: -106.3122185
lat: 42.8619491
eave_height_m: 4.6
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000043.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000043.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000043
quality:
  verdict: HELD
  score: 3.4
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.5
  - 2.5
  footprint_fit: 2.5
  held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
    iteration continues; documented 18.35m N-S stack overshoots 16.3m polygon (wrong-shape),
    north additions extend beyond footprint
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -106.3122185
  lat: 42.8619491
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000007000000df0db3e1fa935ac0b0abc953566e454072f2c759fd935ac087fe092e566e454067a3ce37fd935ac06596f37b516e454080c3faf5f9935ac0477d48ae516e4540bc96900ffa935ac081b79b3b556e4540d9f1bad9fa935ac0c97d062f556e4540df0db3e1fa935ac0b0abc953566e4540
  bbox:
  - -106.3123383
  - 42.8618617
  - -106.3121314
  - 42.8620095
publishable: false
held_reason: below judge pass bar (mean 3.4, verdict HELD); ships with quality noted,
  iteration continues; documented 18.35m N-S stack overshoots 16.3m polygon (wrong-shape),
  north additions extend beyond footprint
---

# 94000043 - North Casper Clubhouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, hash-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SE view (south front + east side)) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING-JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos in shared Wyoming NPS cache 2026-12-30 (already cached; no new NPS fetch); Section 7 continuation read, exterior photos viewed. 1938-39 NYA one-story rammed-earth Pueblo Revival clubhouse, main 39 ft x 50 ft 9 in (11.9x15.5 m), white stucco over rammed earth, concrete foundation/water table, flat red-clay-tile roof. South vestibule 10x24 ft lower roof, plaque panel west / bulletin panel east of entrance; north kitchen addition and NW cement-block storage addition, roofs slightly lower. Heavy plank door with diamond window/strap hinges, stoop/steps/railing, welded-rod ramp west, kitchen door east. 12-light metal-sash windows, concrete sills, recessed openings; two 9-light north kitchen windows; gable-roofed red-tile kitchen chimney like small belltower with arched opening; boxed north gutters. Photos viewed: south front, east, north rear, west (1993).

## Match decision / footprintProblem evidence

Top candidate Overture-named, point-in-footprint (name-sim 1.00), 16.9x16.3 m envelope decomposing into main block + south vestibule strip + north kitchen/storage strip, NE quadrant open, as described. footprintProblem: wrong-shape (single value). Anchor ring vertex-mean, unverified.

## Stages

1 Massing: main hall, lower vestibule, lower north additions, belltower chimney. 2 Openings: plank door, stoop/ramp, recessed panels, 12/9-light windows, kitchen door, chimney arch. 3 Materials: water table, red-tile coping, unlettered sign panel, north gutters. Render viewed vs front photo and iterated: floating wing windows corrected to south wings, red roof slab reduced to tile coping over pale flat roof.

## Palette / heights

White stucco, red clay tile coping/chimney cap, dark wood door/sash. Heights photo-estimated: main 4.6 m, coping 5.0 m, vestibule 3.9 m, north 4.1 m, chimney 7.0 m.

## Gaps / unmodelled complex members

Diamond door window, strap hinges, plaque/sign lettering, railings and interior fireplace not modelled. No Mapillary needed.

## Judge reviews

# Judge review — 94000043 North Casper Clubhouse

Independent judge: a separate agent who did not sculpt this model, judging
very critically against nomination Section 7 + photos and `render.png`
(sculpt.py inspected for hidden elevations/material factors).
Pass bar: mean >= 3.5, no category < 3, footprint fit >= 3.
Ship-everything rule: HELD means below the bar and needing a fix round,
not withheld.

Candidate verification: `candidate.gltf` == `rounds/stage-3.gltf`,
sha256 `e38b655568848bf894c73e607a402012cdaa57adb88f2100ec6ba8610e485f64`
(both files).

## Evidence viewed

Cached NPS files only (no new NPS fetch, no Overpass): Section 7 text
(`94000043.txt`, continuation pp. 10-11) and photo sheet
(`94000043-sheet.jpg`: south front, east side, north rear, west side,
1993). Section 7: 1938-39 NYA one-story rammed-earth Pueblo Revival
clubhouse, main block 39 ft N-S x 50 ft 9 in E-W (11.9 x 15.5 m), two-foot
rammed-earth walls in white painted stucco, concrete foundation extending
as a low water table, no basement, flat roof covered with red clay tile.
South vestibule 10 x 24 ft (3.0 x 7.3 m) with lower roofline, recessed
plaque panel west of the entrance ("Built by the National Youth
Administration 1938") and matching bulletin-board panel east. North
kitchen addition 11 ft 4 in x 22 ft 9 in and NW cement-block storage
addition filling an L, both roofs slightly lower, stuccoed white. Heavy
wood plank main door with single diamond window and three strap hinges,
concrete stoop/steps/metal railing, welded-rod handicapped ramp west of
the entrance, one-light kitchen door in the east elevation. Windows
12-light metal sash, concrete sills, recessed openings extending below
the sills to the water table and equally above; two 9-light windows in
the north kitchen elevation. Gable-roofed kitchen chimney with red tile
roof and arched opening resembling a small belltower; two boxed rain
gutters on the north elevation.

## Identity / footprint check

Identity is confident (Overture-named, point-in-footprint, name-sim 1.00
per README; isolated park building matching the photos). The footprint
fit is not `none` as claimed, however: the documented N-S stack
(vestibule 3.0 + main 11.9 + kitchen 3.5 m) totals ~18.4 m against a
16.3 m N-S footprint envelope, and the model resolves this by compressing
the main hall to 9.4 m deep (code MY0..MY1) while stretching E-W to
16.3 m vs the documented 15.5 m. The resulting proportions — a wide,
shallow hall with an over-wide vestibule — contradict Section 7 and the
front/west photos even though the model fills the polygon. Anchor is
ring vertex-mean, unverified.

footprintProblem: wrong-shape

## Scores (0-5)

| Category | Score |
|---|---:|
| Massing | 3.0 |
| Openings | 2.5 |
| Features | 2.5 |
| Materials | 2.5 |
| Footprint | 2.5 |
| **Mean** | **2.60** |

Verdict: HELD

Pass-bar assessment: fails every leg — mean 2.60 < 3.5, four categories
< 3, footprint 2.5 < 3. HELD = below bar, needs a fix round, not withheld
(ship-everything).

Scoring notes: massing is recognisable (main hall, lower south vestibule,
lower north additions, chimney) but the hall is compressed as above and
the roof reads as a pale slab with a red edge rather than a red-tile flat
roof. Openings: windows render as 4-light dark rectangles, not 12-light
(9-light north) metal sash in recessed openings running sill-to-water-
table; the plank door is near-black with a pale rectangle, no diamond
window or strap hinges (the front photo shows a light-painted door);
plaque/bulletin panels are blank taupe slabs. Features: the unlettered
sign panel sits on the vestibule front, whereas the photo shows the
"NORTH CASPER CLUBHOUSE" sign on the main parapet above/behind the
vestibule; stoop and ramp render as detached floating slabs with no
railings; the belltower chimney is a small grey box whose arched opening
does not read in the render. Materials: walls render mid-grey, not white
stucco, and the roof field is pale trim — in code the flat-roof slabs use
`trim`, with red tile only as coping bands, directly against "flat roof
covered with red clay tile".

## Largest remaining discrepancy

Proportion plus roof: the model is a wide, shallow grey block under a
pale flat roof with red coping, where Section 7 and the photos show a
deeper white-stucco hall (39 ft N-S before additions) under a red clay
tile flat roof, fronted by a narrower, lower vestibule with the sign on
the main parapet above it. The compressed hall / stretched width
(footprint envelope fitted by distorting the documented plan) and the
pale roof field together lose both the Pueblo Revival silhouette and the
red-on-white contrast the nomination calls out.

## Specific fixes

1. Rebuild the plan to documented dimensions (main 11.9 x 15.5 m,
   vestibule 3.0 x 7.3 m, kitchen 3.5 x 6.9 m, NW storage L) and reconcile
   explicitly with the 16.9 x 16.3 m footprint — check latest Overture
   for a corrected footprint and record `wrong-shape` if the polygon
   stands; do not compress the hall to fit it.
2. Roof field in red clay tile (change roof slabs from `trim` to the red
   roof material) on main, vestibule and north additions, keeping the
   lower rooflines; walls to a true white stucco that renders white.
3. Move the sign panel to the main south parapet above the vestibule as
   photographed; recess the plaque (west) and bulletin (east) panels
   into the vestibule front with contrasting insets.
4. Door: light-painted heavy plank door with diamond window and three
   strap hinges; attach stoop/steps and the west ramp to the building
   with metal/welded-rod railings instead of detached slabs.
5. Windows as 12-light metal sash (9-light on north kitchen) with
   concrete sills and the documented recessed opening extending below the
   sill to the water table; verify east/west/north counts against the
   side and rear photos in additional renders.
6. Enlarge/clarify the kitchen chimney as a belltower: arched opening
   legible on the photographed face(s), red tile gable cap, stucco shaft;
   keep the two boxed north gutters but make them read as gutters, not
   wall boxes.

## Re-judge (stage 5)

Independent re-judge (did not sculpt/fix): cached Wyoming NPS Section 7
text + photo sheet (south front, east, north rear, west) re-viewed,
stage-5 `render.png` and `sculpt.py` build5 inspected; no Overpass, no
new NPS fetch. Candidate verified: `candidate.gltf` ==
`rounds/stage-5.gltf`, sha256
`e3a68e0a5e7d22c214fa4a956d149c3cf078585d5eab9c45736083df2d9b733c`.

Identity: confident — Overture-named, point-in-footprint (name-sim
1.00), 1002 E. L St., isolated park building matching the photos.
Stage 5 restores documented proportions (main 15.5 x 11.9 m, vestibule
7.3 x 3.0 m, kitchen/storage north; N-S stack ~18.35 m) instead of
compressing the hall, so the north additions now extend beyond the
16.9 x 16.3 m polygon (south front aligned); anchor ring vertex-mean,
unverified. Correct proportions against a wrong polygon still do not
root in the matched footprint.

footprintProblem: wrong-shape

| Category | Score |
|---|---:|
| Massing | 4.0 |
| Openings | 3.5 |
| Features | 3.5 |
| Materials | 3.5 |
| Footprint | 2.5 |
| **Mean** | **3.40** |

Verdict: HELD

Pass-bar assessment (mean >= 3.5, no category < 3, footprint >= 3):
fails mean (3.40) and footprint (2.5). HELD = below bar, needs a
further round, not withheld (ship-everything); a wrong-shape footprint
is not passed on appearance. Notes: documented hall/vestibule/north
additions at three rooflines, red clay tile roof field, sign moved to
the main parapet, recessed plaque/bulletin panels, light plank door
with diamond window/strap hinges, attached stoop/ramp with railings,
12-light (9-light north) gridded windows in sill-to-water-table
recesses, and enlarged belltower chimney all read or are present in
code. Deductions: walls still render mid-grey rather than white stucco,
the thick red roof slabs overhang/read heavier than the parapet tile
in the photos, sign/plaque/bulletin panels are unlettered blank insets
(the vestibule panels read as louvres), the chimney's arched opening
does not read in the render, and north gutters/downspouts are hidden
in this view.

## Largest remaining discrepancy

Footprint fit: the now-documented 18.35 m N-S stack overshoots the
16.3 m polygon envelope to the north, so the building cannot root in
its matched footprint without either a corrected footprint or a
verified placement; the grey (not white) stucco render is the largest
visual discrepancy.

Regression vs stage 3 (2.60 HELD: 3.0/2.5/2.5/2.5/2.5): no regression;
massing +1.0, openings/features/materials +1.0 each, footprint
unchanged at 2.5 (compression traded for overshoot, honestly recorded
as wrong-shape); mean 2.60 -> 3.40, still HELD.
