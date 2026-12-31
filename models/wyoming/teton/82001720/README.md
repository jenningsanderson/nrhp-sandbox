---
nrhp_ref: '82001720'
name: Madison Museum
state: wyoming
county: Teton
city: Madison Junction
address: Yellowstone National Park
gers_id: 0749e5d3-a558-4245-b12f-28fc448135ad
status: finished
held_reason: null
footprint_problem: none
footprint_evidence: named candidate 0749e5d3-a558-4245-b12f-28fc448135ad v2 'Madison
  Museum' (3.2 m from NRHP point, 128.6 m2, height 3.24 m, name-sim 1.00); outline
  bbox approx 11.1x14.7 m vs documented T-plan approx 41 ft (12.5 m) long, model inset
  to documented stem/wing widths; anchor is footprint ring vertex-mean
lon: -110.8621229
lat: 44.6422541
eave_height_m: 2.95
total_height_m: 4.75
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82001720.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82001720.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82001720
sculpt: sculpt.py
anchor:
  lon: -110.8621229
  lat: 44.6422541
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  source: overture 2026-12-16.0
  version: 2
  wkb: 010300000001000000090000003765b84b2cb75bc01350977b37524640ddff11972db75bc0ae145d72375246400c84ae8e2db75bc0a3586e69355246400c6a09432eb75bc026db6564355246403ceea53a2eb75bc0aa7d3a1e33524640138fd5f72bb75bc04b75012f33524640e40a39002cb75bc03e4b46843552464066e954432cb75bc014cc9882355246403765b84b2cb75bc01350977b37524640
  bbox:
  - -110.8621986
  - 44.642185
  - -110.8620586
  - 44.6423182
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 3.5
  - 3.0
  - 3.0
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: true
---

# 82001720 - Madison Museum

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself plus `rounds/stage-1..3.gltf`; `candidate.gltf` equals stage 3, sha256-verified). Rendered with `pipeline/manual/render_fit.py` (`render.png`, SW corner, cf. nomination southwest-corner photo) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary, no Overpass. Index/county README/JUDGE are the coordinator's; not touched. Status: **PENDING JUDGE**, publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched cache-first sequentially with pauses to shared Wyoming NPS cache 2026-12-31 (no 429); Section 7 read, photos viewed (looking northeast, southwest corner). Built 1930 trailside museum, T-plan approx 41 ft long, former ranger-naturalist stem 13 ft wide, exhibit wing 21 ft 10 in wide, one-story frame on native rubblestone (rhyolite) foundation extending approx 1/3 up the wall with buttresses, large transition log joining foundation to cedar-shingled wall (8-in shingles alternating with 2-in, strong horizontal pattern), upper gable ends vertical boards with diamond and fir-tree cutouts, large log brackets from masonry foundation supporting heavy log-framed cedar-shingled roof, multi-pane casements, large plate glass in exhibit area, terrace with stone slab floor, buttressed retaining walls and wood slab benches.

## Match decision / footprintProblem evidence

`wyoming-matches.json` records[82001720]: named candidate `0749e5d3-a558-4245-b12f-28fc448135ad` v2 "Madison Museum" (3.2 m from NRHP point, 128.6 m2, height 3.24 m, name-sim 1.00) — identity firm by name and T-plan outline; model inset to documented widths inside the slightly larger outline. footprintProblem: `none` (single value). Anchor is the footprint ring vertex-mean, unverified, never the NRHP point.

## Stages

1 Massing: buttressed rubblestone foundation, cedar-shingle T-plan walls, intersecting heavy gable roofs (wing + stem), south stone terrace with retaining wall. 2 Openings/features: large plate-glass exhibit windows south/east/west, multi-pane stem casements, north entrance, large log brackets foundation-to-eave, gable cutout panels (abstracted), slab benches. 3 Materials: transition log band atop stone foundation, alternating shingle course lines, eave bands.

## Palette / heights

Weathered cedar-shingle walls (clapboard texture carries horizontal pattern), darker cedar-shingle roof, pale rubblestone trim/foundation, blue-grey plate-glass accent. Heights: eave 2.95 m, wing ridge 4.75 m estimated from photos vs ML height 3.24 m.

## Gaps / unmodelled complex members

Single-building listing; nothing else to model. Diamond/fir-tree gable cutouts abstracted to small panels (no lettering/cutout geometry); sheared rafter/purlin ends and interior single-room conversion not modelled. No Mapillary needed; NPS photos sufficient.

## Judge reviews

# 82001720 — Madison Museum — Independent Stage-3 Judge

Independent judge (did not sculpt). Read repo `SKILL.md`, building `README.md`,
nomination text/photos in the Wyoming NPS cache, and compared `render.png`
(SW corner) against the nomination photos (looking northeast; southwest corner).

Verification: `candidate.gltf` == `rounds/stage-3.gltf` (md5
`4d37a8f6688c8ec3685737b4f3468d09`, both). `sculpt.py` `FOOTPRINTS` carries
the single modelled outline `0749e5d3-a558-4245-b12f-28fc448135ad` v2
(footprintProblem `none`; no second footprint to carry).

## Scores (0–5)

| Category | Score |
|---|---|
| Massing / roof | 4.0 |
| Openings / bays | 3.5 |
| Features | 3.0 |
| Materials / color | 3.0 |
| Footprint fit | 4.0 |
| **Mean** | **3.50** |

**Verdict: PASS (borderline) — meets pass bar exactly (mean ≥3.5, no
category <3, footprint ≥3); ship with quality noted. Further rounds optional
while improving.**

## Evidence / largest fixes

1. **Recognisable and correctly rooted:** T-plan (~41 ft; 13 ft stem,
   21 ft 10 in exhibit wing), one storey, buttressed rubblestone foundation
   rising ~1/3 of the wall, south stone terrace with retaining wall, large
   plate-glass exhibit windows, intersecting heavy gable roofs — all match
   text/photos. Named footprint (128.6 m², name-sim 1.00), model inset to
   documented widths inside the slightly larger outline: footprint fit 4.0.
2. **Log brackets (largest fix):** documented large log brackets run
   diagonally from masonry foundation to support the heavy log-framed roof;
   model shows thick, regular vertical brown slabs between windows. Make
   them diagonal, log-like, and less slab-regular.
3. **Materials:** walls read as horizontal log coursing rather than cedar
   shingles (8-in alternating with 2-in, strong horizontal pattern — pattern
   present but too log-like/dark); stone foundation/terrace is smooth pale
   blocks, not native rhyolite rubblestone. Variegate stone, lighten and
   fine-grain the shingle walls/roof.
4. **Gable cutouts:** vertical-board gable ends with diamond/fir-tree
   cutouts are abstracted to a single pale rectangle panel. Add at least
   diamond + fir-tree silhouettes on the visible gables.
5. Openings: plate glass and multi-pane casements present and regular;
   north entrance not visible from SW render — undocumented from this view,
   not scored down. Slab benches present but tiny; sheared rafter/purlin
   ends unmodelled (minor).
