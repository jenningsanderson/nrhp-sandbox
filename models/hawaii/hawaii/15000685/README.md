---
nrhp_ref: '15000685'
name: Hotel Honokaa Club
state: hawaii
county: Hawaii
city: Honokaa
address: 45-3480 Mamane St.
gers_id: cb69da4a-c7c9-4f37-8975-3a908852dc35
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues; two-footprint hotel; U-plan/atrium not modelled
lon: -155.46538646666667
lat: 20.07840991666667
eave_height_m: 4.1
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/15000685.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/15000685.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/15000685
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  footprint_fit: 3.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues; two-footprint hotel; U-plan/atrium not modelled
  sculptor_agent: 38f2878d-7593-4a65-a1ce-ee0aabdce82f
  judge_agent: 06e75e42-2e2a-48b3-be51-c10a0d4ce856
  fix_agent: 8076924c-81e2-4ad6-a01a-b9cdc7c04540
  rejudge_agent: 6942ebb2-3244-49f6-a094-56b5279af0ef
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
sculpt: sculpt.py
anchor:
  lon: -155.46538646666667
  lat: 20.07840991666667
  method: combined footprint-ring-vertex-mean (sculpt origin, two footprints)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000083ab973ae36e63c00bb43ba4181434405eb5d727e56e63c0c870862c1c1434409dad7257e56e63c0d74a8d7516143440b5824b6ce36e63c05578e1181314344083ab973ae36e63c00bb43ba418143440
  bbox:
  - -155.4655428
  - 20.0782328
  - -155.4652379
  - 20.0785549
publishable: false
---

# 15000685 - Hotel Honokaa Club

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself;
FOOTPRINTS literal with two GERS ids, Overture versions 1 and 2, lon/lat
outlines at line start). Rounds: stage-1 massing, stage-2 +openings,
stage-3 +materials/refinement (= candidate). Rendered render.png and
compared with nomination evidence. No generator, no photo textures.
Index/county README are the coordinator's; not touched. PENDING-JUDGE.

## Evidence / identity

Section 7 (incl. continuation sheets) read; Photos PDF is a 22,151-byte
placeholder, but nomination Text PDF embeds photos — Photo #1 (Mamane
facade) and #4 (rear/makai facade) viewed. Identity confidence: high,
as a two-footprint building. Queue top candidate cb69da4a (248.2 m2,
point-in-footprint, polygon-overlap 1.00) is the rear block; adjoining
fc39ffe9 (525.1 m2, polygon-overlap 1.00, Overture name "Hotel Honokaa
Club") shares cb69da4a's south edge exactly and is the main-floor
block. Sculpting either alone would ship half the hotel, so both are
sculpted together (primary GERS cb69da4a, the queue top). Third
candidate be5fa46f (105.4 m2, further north/rear) matches the
non-contributing c.1941 rear dwelling (1,284 sq ft) and is excluded.
Heights from text/photos (10 ft guestroom ceilings, single-story street
front, two-level rear addition over basement): main eave 4.1 m, rear
addition total 8.8 m. Overture height 3.51 m on fc39ffe9 noted, not
used as total.

Key evidence: c.1927 plantation-style, single-wall vertical boards,
low-pitch side-facing gable-on-hip totan roof with vented cross gables
and broad overhanging open eaves, covered entrance lanai near center of
front, unused Waipio entrance, brick chimney between entrances, double
ribbon of five louvered windows Waipio front, paired horizontal
sliders Hilo front, 1948 rear second-story addition (2,099 sq ft, six
rooms) under side-facing gable, rear picture windows flanked by 2/2
double-hung sash, cream walls in photos.

## Stages

1. Massing: main block + hip/gable-on-hip roof + cross gables, rear
   addition block + gable roof, entrance lanai slab/platform.
2. Openings: louver ribbon, both entrances, front sliders, six rear
   picture-window groups, rear lower windows/door, side windows.
3. Materials: chimney, lanai posts/rails/steps, landing, foundation
   skirt/floor band, cross-gable vents; cream vertical-board palette.

## Gaps

Irregular/U-plan interior and atrium not modelled (exterior massing
only, footprints are rectangles); basement exposure at rear simplified
to flat base; side fenestration regularized from text; solar panels
(2006) omitted.

## Stage 5 (fix round, re-judge pending)

Addressing independent judge (HELD, mean 3.10) largest discrepancy first:
both roof pitches lowered — main hip ridge 6.1→5.3 m (eave 4.1 m,
0.85 m overhang kept), rear addition walls to 7.0 m and ridge
8.8→8.1 m so eave sits just above upper window heads; sculpt TOTAL
updated to 8.1 m. Cross gables rebuilt as low street-facing vented
gablets at each end (triangular gable plane near facade, ridge
front-to-rear, trim vent panel with slats), not caps on the slope.
Atrium/U-plan suggested by recessed court bays inset in both side walls
near the rear of the main block (roof/envelope unchanged) with court
windows; rear base stepped with terrace slab, exposed basement band,
level bands, basement windows, second makai ground-level entrance, and
enclosed staircase volume at the Waipio end of the rear facade. Front:
five invented Hilo sliders replaced by paired horizontal sliders plus
perpendicular 2/2 sash right of lanai; louver ribbon rebuilt as double
band of five; lanai widened with dark recessed opening, trim doors and
capped concrete step walls. Sides differentiated per Section 7 (Waipio
kitchen jalousie ribbon + upper picture/sash, Hilo screened sash);
accent changed to sage/blue-grey for window trim/glass and chimney made
a distinct metal-clad ("roof" material) stack, tallest element. Note:
the shared palette has one accent material, so the louver ribbon's
dark reddish-brown cannot be separated from sage window trim — ribbon
is distinguished by its double-band geometry instead. Quality verdict
unchanged; re-judge pending.

## Judge reviews

# Independent judge — 15000685 Hotel Honokaa Club

Judge: independent judge (did not sculpt). Candidate = stage-3
(`candidate.gltf` hash-matches `rounds/stage-3.gltf`). Viewed `render.png`
plus judge-rendered 8-azimuth orthographic views of `candidate.gltf`
(front az0/315, sides az90/270, rear az180) against nomination evidence.

Evidence re-read: Section 7 continuation sheets pp.1–7 in cached
`.cache-nrhp-match/nps-hi/15000685-Text.pdf`; the separate Photos PDF is a
22,151-byte placeholder (not digitized), but the Text PDF embeds the photo
log/photos — viewed Photo #1 (Mamane facade), #3 (Hilo side), #4 (rear/
makai facade). Identity/footprint caveats from README/sculpt.py noted:
two adjoining Overture footprints sculpted as one building (cb69da4a rear
block + fc39ffe9 main block, shared edge, both overlap 1.00; the
non-contributing rear dwelling correctly excluded).

## Scores (0–5, pass bar mean ≥3.5, none <3, footprint ≥3)

| Category | Score |
|---|---|
| Massing / roof | 3.0 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.10** |

**Verdict: HELD** (mean below 3.5).

## What is right

Correct two-part composition: single-story street block under a broad
hipped totan roof, taller 1948 rear addition under a side-facing gable,
covered entrance lanai near the center of the Mamane facade, unused
Waipio entrance, chimney between the entrances, five-window louver ribbon
on the Waipio front, and six rear guest-room groups of picture window
flanked by sash (Photo #4 rhythm is captured). Cream vertical-board walls
and light metal roof are the right palette; solar panels correctly omitted
as a minor 2006 alteration is acceptable, though they are visible in
Photo #1.

## Largest discrepancy

The roofs are too steep and the cross gables do not read. Photo #1 shows a
low-pitch gable-on-hip main roof with broad overhanging open eaves and a
low, wide vented cross gable at each end whose triangular gablet faces the
street; the model instead has a tall hip (eave 4.1 m to ridge 6.1 m) with
two small pyramid-like caps sitting on the front slope. The rear addition
roof (7.3→8.8 m) likewise reads as a steep barn gable in side views,
where Photo #4 shows a very low-pitch roof with a thin eave line barely
above the upper windows. Roof pitch is this building's main silhouette
feature, and it is currently overstated on both blocks.

## Other discrepancies

- Solid-block plan: both Overture rectangles are filled solid, so the
  irregular/U-plan with its open-air atrium (Section 7 pp.1, 5) is absent
  and the model is a single mass ~25×30 m. Outer envelope/identity are
  right (hence footprint 3.0), but the atrium void and the L-shaped
  guest-room wing should at least be suggested. Flat base also erases the
  slope: Photo #4 shows three levels exposed at the rear (basement, main,
  addition) with the enclosed Waipio-end staircase; the model puts rear
  lower windows on the same flat-based wall with no stair tower and only
  one rear door (text: two ground-level makai entrances).
- Front openings partly invented: five Hilo-front sliders in a row vs text
  "paired horizontal slider windows" plus a 2/2 double-hung sash
  perpendicular to the street right of the lanai (missing/misplaced).
  Louver ribbon is a single row of tall dark windows; text says a double
  ribbon/band of five louvered openings. Lanai reads as a small projecting
  porch with its own flat slab; in Photo #1 it is a wider, darker recessed
  opening under the main eave with low capped concrete walls flanking the
  steps.
- Side fenestration is a regularized 5+2 window grid on both sides.
  Section 7 gives specific, different side elevations (Waipio: enclosed
  stair, kitchen jalousie ribbon, louver opening, picture+sash above;
  Hilo: screened double-hung/jalousie windows, basement steps) — none of
  that differentiation is present. Over-regularization without evidence.
- Materials: window trim is near-black throughout; photos show sage/
  blue-grey painted trim, and the louver ribbon is dark reddish-brown.
  Chimney is pale/plain where text says brick clad in metal — it is also
  the tallest element in Photo #1 and should read as a distinct stack.
  Cross-gable vents are dark slabs rather than wood-vented gablets.

## Regression / detail pass

Stage 3 vs stage 2: chimney, lanai posts/rails/steps, foundation skirt,
vents — evidence-based additions, no regression; openings stay regular
rectangles with a clean rear rhythm (diagonal panelization in renders is
a rendering artifact, not geometry). Silhouette detail check: chimney
present and correctly placed between entrances, no invented towers/signs;
but the cross gables — a named silhouette detail in text and Photo #1 —
are effectively missing as gablets, which is the detail-pass failure.

## Specific fix instructions (next round)

1. Lower both roof pitches: main ridge to ~5.2–5.4 m with the hip/gable-on-
   hip form and ≥0.85 m overhang kept; rear addition ridge to ~8.0–8.2 m
   so the eave sits just above the upper window heads as in Photo #4.
2. Rebuild the cross gables as low street-facing gablets at each end of the
   main roof (triangular vented gable plane flush with/near the facade,
   ridge running front-to-rear into the main roof), not caps on the slope.
3. Suggest the atrium/U-plan (notch or recessed court on the makai side of
   the main block) and step the rear base down to expose the basement
   level; add the enclosed staircase volume at the Waipio end of the rear
   facade and the second makai ground-level entrance.
4. Front: two paired Hilo sliders + the perpendicular 2/2 sash; double-band
   louver ribbon in dark reddish-brown; widen/recess the lanai under the
   main eave with capped concrete step walls.
5. Differentiate side elevations per Section 7 pp.3–4 (jalousie ribbon and
   stair on Waipio, screened sash on Hilo) instead of the identical grid;
   sage/blue-grey window trim; distinct metal-clad chimney stack.

## Re-Judge (independent, stage-5)

Re-judge: independent judge (did not sculpt or fix). Candidate = stage-5
(`candidate.gltf` hash-matches `rounds/stage-5.gltf`, differs from stage-3).
Viewed `render.png` plus judge-rendered 8-azimuth views (Mamane facade
az0/315, sides az90/270, opposite/makai rear az180) against Section 7
continuation pp.1–7 and embedded Photos #1–#4 in
`.cache-nrhp-match/nps-hi/15000685-Text.pdf`; separate Photos PDF is the
22,151-byte not-digitized placeholder.

| Category | Score |
|---|---|
| Massing / roof | 3.5 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.5 |
| Footprint fit | 3.0 |
| **Mean** | **3.30** |

**Verdict: HELD** (mean below 3.5).

Stage-5 fixes verified in part: both roof pitches lowered (total height
8.8 m → 8.1 m; main roof now low-pitch gable-on-hip with broad overhang,
rear addition eave just above the upper window heads as in Photo #4),
front openings corrected (double-band louver ribbon on the Waipio front,
paired Hilo sliders, perpendicular sash by the lanai), lanai widened and
recessed under the main eave with steps/capped walls, side elevations
differentiated instead of the identical grid, enclosed staircase volume
and second makai ground-level entrance added at the rear, rear base
stepped/sloped to suggest the basement level, sage/teal trim and a
distinct metal-clad chimney stack. Regression check vs stage-3: no
opening regression — windows stay regular rectangles, rear
picture-window-flanked-by-sash rhythm intact, no invented towers/signs;
the grey sloped skirt at the rear base reads as a wedge/ramp rather than
exposed basement wall, and the lanai back wall reads as a solid teal
glass panel, both minor regressions in legibility. Detail pass: chimney
between entrances correct, but the cross gables still fail as a named
silhouette detail (below).

Largest remaining discrepancy: the cross gables still do not read as
cross gables — they remain small pyramid-like vented caps sitting inset
on the front roof slope, where Section 7 p.1 and Photo #1 show low, wide
wood-vented gablets at each end with the triangular gable plane facing
the street near the facade. Secondary: the plan is still two solid
Overture rectangles with no atrium void or L-shaped guest-room wing
(Section 7 pp.1, 5; footprint 3.0 for correct outer envelope/identity),
the louver ribbon is dark teal rather than dark reddish-brown, and the
three rear levels are only suggested by the sloped skirt rather than
exposed as in Photo #4.
