---
nrhp_ref: '14001006'
name: Algona Junior and Senior High School Building and High School Building Annex
state: iowa
county: Kossuth
city: Algona
address: 213 & 301 S. Harlan St.
gers_id: ccb32636-80c0-41df-861c-6b6df9841966
overture_version: 4
status: held
held_reason: "complex-partial gate: only eastern strip of 1951 annex modelled on ccb32636-80c0-41df-861c-6b6df9841966, annex fragmented across adjoining footprints, 1931 main school unmodelled; coordinator must scope full complex or record partial before publish"
lon: -94.23452
lat: 43.0675544
eave_height_m: 5.6
total_height_m: 6.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14001006.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14001006.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14001006
sculpt: sculpt.py
anchor:
  lon: -94.23452
  lat: 43.0675544
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 4
  footprint_wkb_hex: 0103000000010000000500000029d83510018f57c0fc975aa5aa884540c31d5ec6038f57c0445ec598aa884540da4823b0038f57c0721b6899a08845404103fbf9008f57c02b55fda5a088454029d83510018f57c0fc975aa5aa884540
  bbox: [-94.2346054, 43.0674011, -94.2344346, 43.0677077]
publishable: false
footprint_problem: one-of-several
quality:
  verdict: HELD
  mean: 2.70
  scores: {massing_roof: 2.5, openings_bays: 3.0, features: 3.0, materials_color: 3.5, footprint_fit: 1.5}
  footprint_problem: one-of-several
  held_reason: "complex-partial gate: only eastern strip of 1951 annex modelled on ccb32636-80c0-41df-861c-6b6df9841966, annex fragmented across adjoining footprints, 1931 main school unmodelled; coordinator must scope full complex or record partial before publish"
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 14001006 - Algona Junior and Senior High School Building and High School Building Annex

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself
(final clean script = stage 5). Rounds `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement),
`stage-5.gltf` (= candidate, judge-fix round; no stage 4, judge gate). `render.png` via `pipeline/render_gltf_png.py`,
compared with nomination photos. No generic generator, no photo textures.
Status: **held** (independent judge 2026-12-31, mean 2.60, HELD; see JUDGE.md). Index/county README are the coordinator's;
not touched here. Nomination PDFs cache-first from NPS npgallery
(sequential, no 429); Section 7 read, photos viewed as noted.

## Evidence
Section 7 + Photos 1-5/18/19 + site plan/annex elevations (Photos PDF not digitized): 1931 Classical Revival school east of Harlan; 1951 annex SW corner Harlan/Nebraska, one story+basement, brick, glass-block+hopper walls N/W/S upper, 2.5 ft metal panel strip, metal coping, flat roof, basement sliding windows, NE-corner entrance stone pilasters/curved awning/SCHOOL ANNEX lettering, overhead door+ramp+chimney north. Mapillary not needed.

## Footprint / match
COMPLEX-PARTIAL + FRAGMENTED: matched ccb32636 (13.5x33.9 m) is only the eastern strip of the 1951 annex; adjoining footprints bbf2ab8b/b18f56c3/ad928e0f/201bc9cb tile the rest of the annex west/south. The 1931 main school is separate footprint fe0e71e4 (47x63 m, east of Harlan) and is NOT modelled. Annex form modelled on matched footprint only; glass-block west wall shown on fragment west face.

## Stages
1 annex block+flat roof+chimney; 2 glass-block walls W/N/S, overhead door, NE entrance/awning/pilasters, secondary door, basement windows; 3 metal panel strip, coping, letter ticks, plinth.

## Gaps
Main school unmodelled; annex full extent fragmented across footprints (see footprint_problem); lettering as ticks; awning flat approx of curved metal.

## Judge
Independent judge (did not sculpt) 2026-12-31: mean 2.60 (massing 2.5, openings 2.5, features 3.0, materials 3.5, footprint 1.5), verdict HELD, status held. footprint_problem checked: CHECKED complex-partial gate: matched ccb32636-80c0-41df-861c-6b6df9841966 (13.5x33.9 m) is only the eastern strip of the 1951 annex; adjoining footprints bbf2ab8b/b18f56c3/ad928e0f/201bc9cb tile the rest of the annex west/south, and the 1931 main school (separate footprint fe0e71e4, 47x63 m, east of Harlan) is NOT modelled. Coordinator must model/scope the full complex or record partial before publish. Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Annex improved within the matched-footprint scope only: west face -- an
Overture segmentation cut through the annex, not its true west elevation --
is now left plain brick (invented west glass-block wall, secondary door and
west basement windows removed); glass-block on the true north/south
elevations rebuilt as a regular grid of small blocks with hopper row (no
bowtie/X panels); east elevation articulated with basement sliding windows
and the insulated metal panel strip/coping/plinth now continuous on all
faces, on-plan. The 1931 main school (fe0e71e4) remains **unmodelled and
flagged**; complex-partial gate unchanged -- coordinator must still scope
the full complex or record partial before publish. Saved
`rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains
**held** pending independent re-judge; quality scores unchanged.
