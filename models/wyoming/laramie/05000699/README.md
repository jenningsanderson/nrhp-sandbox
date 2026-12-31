---
nrhp_ref: 05000699
name: Lulu McCormick Junior High School
state: wyoming
county: Laramie
city: Cheyenne
address: 2001 Capitol Ave.
gers_id: fccd480f-160a-4799-9687-74d59070afae
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: none
footprint_evidence: named candidate fccd480f Emerson Building (nomination other name),
  point-in-footprint, score 90, 3669.1 m2, height 10.04 m, T plan 72.5 m facade x
  64 m deep; nomination dimensions as OCRd (105x58/88 ft) irreconcilable with footprint/photos,
  footprint governs
lon: -104.8173674
lat: 41.1369458
eave_height_m: 10.0
total_height_m: 18.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000699.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000699.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000699
sculpt: sculpt.py
anchor:
  lon: -104.8173674
  lat: 41.1369458
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 3
  wkb: 01030000000100000010000000e85d06ad51345ac068a4ef7f91914440b5311b0959345ac02fe69df98b914440c8354fbf55345ac06adb300a829144401618b2ba55345ac01de2c4fc819144403599f1b652345ac06f2d93e178914440f77fc4654b345ac06c2f58607e9144405ccccf0d4d345ac09f30726083914440aa108fc44b345ac021f5e857849144402c06b4194c345ac009f599588591444093ee9d8749345ac00e7e8747879144408cc9d1d24b345ac0b148b8358e914440c0a5ad5b4e345ac0e87b574e8c914440377aebb24e345ac0a0f76b578d914440547655fb4f345ac0b2f2cb608c9144400c68339850345ac0d5c276418e914440e85d06ad51345ac068a4ef7f91914440
  bbox:
  - -104.8179343
  - 41.1365015
  - -104.8169879
  - 41.1372528
publishable: false
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.0
  - 3.5
  - 3.0
  - 3.5
  footprint_fit: 3.5
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 05000699 - Lulu McCormick Junior High School

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched paced/sequentially to shared Wyoming NPS cache 2026-12-31; Section 7 continuation sheets read, photos viewed (west front oblique and straight-on, entrance detail, east/rear and north side). 1929 Collegiate Gothic dark red brick school (now Emerson Building), terra cotta portals/panels/finials, raised basement, three-story central portion flanked by two-story north/south portions, T-shaped plan with east gym/auditorium stem, three Tudor-arch west portals with flagstone steps, formal north/south entrances west of centre, grouped triple-light window bays separated by brick pilasters with terra-cotta caps, windowless end bays with brick rectangles, ashlar watertable, string courses, balustrade-like terra-cotta cornice, flat concrete/steel roof, tall east gym chimney, some rear windows bricked over. Public Schools in Cheyenne MPS; building-specific nomination.

## Match decision / footprintProblem evidence

Top candidate fccd480f-160a-4799-9687-74d59070afae v3 named "Emerson Building" (OpenStreetMap + Microsoft ML Buildings, 3669.1 m2, height 10.04 m, score 90, point-in-footprint) -- identity firm: Emerson Building is the nomination's other name. Outline T plan: 72.5 m west facade, main bar ~42 m deep, east stem to 64 m total depth. The nomination's dimensions as OCR'd (105 ft N-S, 58/88 ft E-W) cannot describe this block-long building in the photos (likely dropped leading digits in the scan); footprint/photo size governs and the discrepancy is recorded rather than modelled. footprintProblem: `none`. Anchor is the footprint ring vertex-mean, unverified.

## Stages

1 Massing: T plan -- two-story south/north wings, three-story central block, east gym stem, projecting terra-cotta entrance screen, flat roofs, pale rooftop penthouse from the west-front photo. 2 Openings/features: three Tudor-arch portals + steps, triple-light grouped bays at two (wings) and three (centre) levels plus basement windows, windowless end-bay panels, north/south arched entrances with steps and side window groups, tall east gym windows with some bricked panels, gym chimney and rear stair tower. 3 Materials: ashlar watertable, string courses, terra-cotta cornice/parapet bands, west pilasters with finials, spandrel and under-parapet terra-cotta panels; brick texture carries the dark red colour. Render (west front) viewed: symmetrical Collegiate Gothic massing, entrance screen and grouped bays read against the photos.

## Palette / heights

Dark red brick walls (brick texture carries the colour), grey flat roof, dark window accent, pale terra-cotta trim. Wings parapet 10.0 m (footprint height 10.04 m), centre 13.2 m, finials ~14.6 m, gym chimney 17.6 m, total 18.9 m including centre finial; estimated from photos/story heights.

## Gaps / unmodelled complex members

Single-building listing. Terra-cotta polychrome/floral ornament abstracted as panels/finials; interior auditorium/gym not modelled; parking lots/landscaping are site features. Rooftop penthouse position approximate from one photo.

## Stage 5 fix (2026-12-31, judge HELD 3.2, footprintProblem none)
Addressed judge fix list: west entrance screen rebuilt taller (to second-story height) and deeper, with terra-cotta spire/finial pinnacles at its corners and between the arches, recessed dark twin-leaf doors behind the open Tudor arches, label band, and full-width flagstone stoop; central block made symmetrical about the entrance axis (four grouped bays each flank, aligned with the three entrance bays above; pilasters symmetric); window groups simplified to dark triple-light units in brick bays (white mullion lattice removed, bay rhythm regular); watertable and string/cornice bands thinned, dark-red brick deepened so terra cotta accents; wing end bays sharpened as windowless brick rectangles with proud terra-cotta outline; rooftop penthouse size/position checked against the west-front photo and trimmed. West-front render viewed against nomination photos. `candidate.gltf` == `rounds/stage-5.gltf` (sha256-verified, clean rerun). Pending re-judge; JUDGE.md/index untouched.

## Judge reviews

# Judge review — 05000699 Lulu McCormick Junior High School

Independent stage-3 judge (not the sculptor), 2026-12-31. Render and
`sculpt.py` compared against nomination Section 7 and photos in the shared
Wyoming NPS cache (no new NPS fetch; no Overpass).

- Identity: 2001 Capitol Ave., Cheyenne, Laramie County, Wyoming (Emerson
  Building). GERS `fccd480f-160a-4799-9687-74d59070afae` v3.
- Evidence: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000699.pdf ·
  https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000699.pdf ·
  https://npgallery.nps.gov/AssetDetail/NRIS/05000699
- Candidate identity verified: `candidate.gltf` is byte-identical to
  `rounds/stage-3.gltf` (sha256
  `29943128a71e8217c2f1cbcf1f5b4dd18005bfdd1f38b133d8d7c46f6ab0c83c`).
- footprintProblem: `none` — footprint is named "Emerson Building" (the
  nomination's other name), point-in-footprint, T plan occupying the block
  as described/photographed. The Section 7 dimensions as OCR'd
  (105 × 58/88 ft) are irreconcilable with the block-long building in the
  photos and the 72.5 m facade; identity is firm, so this is recorded as a
  text/footprint size conflict, not a wrong building.

## Scores (stage 3, unchanged)

| Category | Score |
|---|---:|
| Massing / roof | 3.5 |
| Openings / bays | 3.0 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 3.5 |
| **Mean** | **3.2** |

Verdict: **HELD** — bar is mean ≥ 3.5, no category < 3, footprint fit ≥ 3.
Ship-everything applies: it ships with quality noted, and iteration continues.

## Reasoning

Correct T plan, raised basement, two-story north/south wings flanking a
three-story centre, flat roofs, triple-light grouped bays, three Tudor-arch
west portals with steps, north/south entrances, east gym stem with tall
chimney and some bricked windows, pilasters/finials and terra-cotta bands
are all present. But the character-defining west entrance reads as a plain,
low, pale one-story screen, where the photos show a tall, richly modelled
terra-cotta portal composition rising well into the second story with
spire-like finials; the window groups render as noisy white lattice rather
than dark grouped lights separated by brick pilasters, and the central
flanking bay groups are visibly asymmetric (three groups one side, four the
other) against the symmetrical facade and the documented nine bays each
side. The pale watertable/string-course bands are too tall and bright,
flattening the dark-red brick Collegiate Gothic reading.

**Largest discrepancy:** the undersized, unornamented entrance screen —
the building's signature feature is the least convincing element in the
render, compounded by the asymmetric central bays.

## Stage-5 fix list (concrete)

1. Rebuild the west entrance screen taller and deeper: raise the portal
   composition toward second-story height, add terra-cotta spire/finial
   pinnacles at its corners and between arches, recess the twin-leaf doors
   behind the open Tudor arches, and give the flagstone stoop its full width.
2. Make the central block symmetrical about the entrance axis: equal grouped
   bays each side (documented nine window bays per flank), aligned with the
   three entrance bays above the screen.
3. Darken/simplify window glazing: reduce white mullion lattice so each
   triple-light group reads as dark lights in a brick bay; keep bay rhythm
   regular (regression/detail check — no irregular overlapping shapes).
4. Thin and tone down the watertable band (ashlar + light brick, not a tall
   pale plinth) and the string courses; deepen the dark-red brick so the
   terra cotta accents rather than dominates.
5. Sharpen wing end bays as clearly windowless brick rectangles, and check
   the rooftop penthouse size/position against the west-front photo.

## Independent stage-5 re-judge (2026-12-31, did not sculpt/fix)
Candidate verified `candidate.gltf` == `rounds/stage-5.gltf`, sha256 `0baf4a65f7b34deba02ecbe05f85469db660a44cb82e6922a9d4078131fb5514`. Render vs cached NPS photos/text re-checked.
Scores: massing/roof 3.5, openings/bays 3.0, features 3.5, materials/color 3.0, footprint fit 3.5 (mean 3.3). footprintProblem `none`.
Verdict: **HELD** (mean <3.5; shipped, noted).
Largest discrepancy: window groups now over-scaled dark bands merging across brick pilasters (photo: discrete triple lights in brick bays); entrance screen taller/symmetric but still small and finials token vs rich terra-cotta portal; penthouse placement/size still approximate.
Regression: window simplification traded white lattice for merged bands — bay rhythm regular but pilaster separation regressed; no other over-complication.
