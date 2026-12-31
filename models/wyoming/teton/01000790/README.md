---
nrhp_ref: 01000790
name: Queen's Laundry Bath House
state: wyoming
county: Teton
city: Yellowstone National Park
address: Sentinel Meadows, Lower Geyser Basin
gers_id: acd00359-8566-4ee6-a8c2-919fec839885
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: Named candidate acd00359-8566-4ee6-a8c2-919fec839885 v1 'Queen's
  Laundry Bath House' (OSM, point-in-footprint, name-sim 1.00, score 115, 17.3 m2);
  outline ~6.6x2.7 m vs documented 5.79x2.49 m — identity firm, modelled at documented
  size.
lon: -110.8705705
lat: 44.5636746
eave_height_m: 1.83
total_height_m: 2.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000790.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000790.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000790
sculpt: sculpt.py
anchor:
  lon: -110.8705705
  lat: 44.5636746
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 1
  wkb: 0103000000010000000500000085f46ff2b6b75bc0aa32422e27484640196c8f83b7b75bc0810fb97427484640a899a4e8b7b75bc0526342cc2548464013228557b7b75bc01146a2862548464085f46ff2b6b75bc0aa32422e27484640
  bbox:
  - -110.8705999
  - 44.5636452
  - -110.8705412
  - 44.5637041
publishable: true
quality:
  verdict: PASS
  score: 3.6
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.5
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 01000790 - Queen's Laundry Bath House

Bespoke sculpting script `sculpt.py` (no arguments; writes `candidate.gltf`, copied byte-identical to `rounds/stage-5.gltf`; stages 1-3 preserved in `rounds/`). Rendered with `pipeline/manual/render_fit.py` and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/JUDGE are the coordinator's; not touched by the stage-5 fixer. Status: **pending-rejudge** (stage-3 held), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first 2026-12-31 to the shared Wyoming NPS cache (200, paced sequential, no 429); Section 7 + continuation read, photos viewed (views NE/SW/W/NW, south wall with tiny window, interior partition). 1881 two-room pine-log bath house, 8ft2in x 19ft centre-to-centre, vee-notched 6-9in logs, centre partition, rooms 7.5x9ft and 7.5x8ft8in. Shed roof originally ~6ft at front (west) to under 5ft rear (east) on three purlins, puncheons and dirt — roof gone at nomination (materials: roof gone; only front purlin remains), modelled roofless as photographed, not reconstructed. Larger room door 4.5x2.5ft one foot south of partition, 5x12in window cut half through a south-wall log; smaller room unfinished doorway gap in west wall; interior logs hewn flat, no floor evidence.

## Match decision / footprintProblem

Named candidate acd00359-8566-4ee6-a8c2-919fec839885 v1 'Queen's Laundry Bath House' (OSM, point-in-footprint, name-sim 1.00, score 115, 17.3 m2); outline ~6.6x2.7 m vs documented 5.79x2.49 m — identity firm, modelled at documented size.

footprint_problem: `none` (single value). Anchor is the footprint ring vertex-mean, unverified, never the NRHP point.

## Stages

1 Massing: roofless log walls at documented plan, west front 1.83 m / east rear 1.45 m with sloped end tops, centre partition, surviving front purlin. 2 Openings: west door south of partition, unfinished west gap, tiny south window. 3 Materials: horizontal log courses, corner notch ends, weathered grey-brown logs (clapboard texture carries colour). Render from SW/west front viewed against photos: low roofless two-room log ruin reads correctly.

## Palette / heights

Weathered grey-brown pine logs, dark openings. Heights documented: front ~6ft = 1.83 m, rear <5ft = 1.45 m modelled, purlin top 2.0 m.

## Gaps / unmodelled complex members

Single-building listing. Travertine mound/spring, dead trees are site features, not modelled. Interior hewn faces abstracted.

## Stage 5 fix (pending re-judge)

Stage-3 independent judge: mean 2.6, HELD (massing 3.0, openings 1.5, features 2.0, materials 2.5, footprint 4.0). Stage 5 addresses its largest fixes: the solid prism is replaced by a hollow two-room shell with 0.23 m log walls, visible interior void/earth floor and a full-height partition with stepped shed-slope top; the door, unfinished west gap and 5x12in south slot are now plain documented voids/recess with no frames, panes or transom; the front purlin is a dark round log with slight overhang, log courses are thin dark shadow lines and corner notch ends are small and muted. Documented 5.79x2.49 m plan, west-high/east-low roofless profile and no reconstructed roof retained. `candidate.gltf` == `rounds/stage-5.gltf`; `render.png` re-rendered from the west/south-west and viewed against the nomination photos. FOOTPRINTS/anchor unchanged; JUDGE.md and county index untouched by the fixer.

## Judge reviews

# 01000790 — Queen's Laundry Bath House — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`, building `README.md`,
nomination Section 7 and photos in the Wyoming NPS cache, and compared
`render.png` against them. footprintProblem: `none`.

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (sha256
`5d9fa84a2febb7afd0ac1465fb573235b01947567fa6f3aa2639cff46b03df82`, both).

## Scores (0–5)

| Category | Score |
|---|---:|
| Massing / roof | 3.0 |
| Openings / bays | 1.5 |
| Features | 2.0 |
| Materials / color | 2.5 |
| Footprint fit | 4.0 |
| **Mean** | **2.60** |

**Verdict: FAIL — below pass bar (mean ≥3.5, no category <3, footprint ≥3);
ship with quality noted, iterate (stage 5+).**

## Largest fixes

1. **Hollow the ruin (largest).** Photos show an open, roofless two-room log
   shell with visible interior/partition. The render's top is a solid dark
   fill to rear-wall height with only the partition tip showing — it reads as
   a capped box, not a ruin. Build real wall thickness/interior void, hewn
   inner faces, and the centre partition full height.
2. **Openings are invented glazing.** Documented: 4.5×2.5 ft door south of
   partition, unfinished west gap in the smaller room, and a 5×12 in slot cut
   half through a south-wall log. Render shows a panelled door with glazed
   transom, a large framed four-pane window where the unfinished gap belongs,
   and a framed four-pane south window. Replace all three with plain dark
   voids at documented sizes; no frames, panes, or transom.
3. **Purlin and trim are too pale/squared.** The surviving front purlin reads
   as a bright squared beam overhanging both ends; pale course bands and
   stacked corner blocks read as applied trim, not vee-notched weathered
   6–9 in logs. Darken/weather, round or shrink the purlin, mute bands/corners.
4. Keep: documented 5.79×2.49 m plan inside the named outline, west-high /
   east-low roofless profile, and no reconstructed roof — those are right.

---

# Independent Stage-5 Re-judge — 2026-12-31

Independent critical judge (did not sculpt/fix). Read `SKILL.md`, README,
prior JUDGE, nomination text/photos in Wyoming NPS cache, and `render.png`.
footprintProblem: `none`. Verified `candidate.gltf` == `rounds/stage-5.gltf`
(sha256 `73c50197b6e87adf8bd9d3f8de5b688a48e10011b61ee82c3233698e88c999ef`, both).

| Category | Score |
|---|---:|
| Massing / roof | 4.0 |
| Openings / bays | 3.5 |
| Features | 3.5 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.60** |

**Verdict: PASS — mean ≥3.5, no category <3, footprint ≥3.**

Stage-5 fixes land: hollow roofless two-room shell with visible interior void
and full-height stepped partition (no longer a capped box); west door and
unfinished gap are plain dark voids with no frames/panes/transom, tiny south
slot present on the short end; dark front purlin and muted notch ends.
Remaining defects (not blocking): logs read uniform chocolate-brown rather
than weathered grey-brown, courses are thin regular shadow lines, interior
hewn faces abstracted, door void shows striped interior banding. Keep
documented 5.79×2.49 m plan, west-high/east-low profile, no reconstructed roof.
