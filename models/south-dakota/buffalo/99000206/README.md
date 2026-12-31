---
nrhp_ref: '99000206'
name: Bank of Buffalo County
state: south-dakota
county: Buffalo
city: Gann Valley
address: Main St.
gers_id: b9e3f106-80c8-4fc7-b6db-0527747e0d9d
status: held
held_reason: "held: bank/neighbour split in merged footprint inferred (footprint 2.5)"
footprint_problem: merged
lon: -98.986770475
lat: 44.032960675
eave_height_m: 4.2
total_height_m: 5.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000206.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000206.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000206
sculpt: sculpt.py
anchor:
  lon: -98.986770475
  lat: 44.032960675
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json candidate 0)
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000005000000db183be125bf58c04d767d303a0446400f3a32a028bf58c0fa77222d3a044640869b429d28bf58c0c15774eb350446401cdab6de25bf58c0a915a6ef35044640db183be125bf58c04d767d303a044640
  bbox:
  - -98.9868546
  - 44.0328955
  - -98.9866864
  - 44.0330258
quality:
  verdict: HELD
  score: 3.20
  footprint_fit: 2.5
  massing_roof: 3.5
  openings_bays: 3.0
  features: 3.5
  materials: 3.5
  held_reason: "held: bank/neighbour split in merged footprint inferred (footprint 2.5)"
  review_status: independent re-judge 63b41638-e068-42b4-99e4-042eba3ff1fd 2026-12-31 (stage 5, see JUDGE.md); stage-3 judge d96617d4-34b4-41bb-b7eb-0d843f071b02
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 99000206 - Bank of Buffalo County

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; candidate hash-verified equal to `rounds/stage-5.gltf`). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary needed. Status: **held pending re-judge after stage-5 fix** (stage-3 HELD, mean 3.10, independent judge 2026-12-31, see JUDGE.md), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched (4-p. Photos PDF viewed: east front with picture window/entry porch and taller south neighbour; south elevation with door/window band). Section 7: NW corner Osman/Main, 23x35 ft, brick veneer, shed roof, parapets/corbel bands/concrete arches (5 east, 8 south), SW chimney. PDFs cache-first in the shared South Dakota NPS cache (`99000206-Text.pdf`, `99000206-Photos.pdf`, extracted text + rendered photo pages viewed 2026-12-31).

## Match decision / footprintProblem evidence

Top candidate b9e3f106 v1 accepted as location (point-in-footprint, score 90) but footprint 13.4x14.4 m/194 m2 is merged/too-big vs documented 7.0x10.7 m/75 m2 - photos show taller adjoining building to the south inside the outline. Documented block modelled against east/north edges. No duplicate GERS. Anchor vertex-mean, unverified. footprintProblem (single value): `merged`.

## Stages

1 massing: documented-size brick block in NE of merged footprint, shed roof, east/south parapets. 2 identity: picture windows, NE entry porch, south door+5 windows, west window, chimney. 3 refinement: foundation, corbel bands, 5+8 concrete parapet arches.

## Palette / heights

Dark red-brown brick, asphalt shed roof, concrete trim/arches. Heights photo-estimated: eave 4.2 m, parapet 4.85 m, chimney 5.1 m.

## Gaps / unmodelled

Exact bank/neighbour split inside merged footprint inferred from documented dimensions + photos; north elevation openings not evidenced.

## Judge (2026-12-31, independent, agent d96617d4-34b4-41bb-b7eb-0d843f071b02)

Scores massing/roof 3.5, openings/bays 3.0, features 3.0, materials 3.5, footprint fit 2.5; mean 3.10; verdict **HELD**. Largest discrepancy: Footprint/placement: the documented 7.0x10.7 m bank is placed by inference in the NE of a merged 13.4x14.4 m outline that also contains the taller south neighbour in the photos, and the NE entry porch projects east beyond the footprint edge. East picture windows are oversized merged grids versus the pair of fixed-sash windows with transoms in Section 7/photo. Full review + fixes in JUDGE.md.

## Stage 5 fix round (2026-12-31)

Stage 5 fix (2026-12-31): documented 10.7x7.0 m block shifted west so the recessed NE entry porch (brick cheeks, concrete cap, door+transom on recessed back wall) stays inside the footprint east edge; east front resized to a pair of picture windows with transoms and concrete lug sills; south door at west end with five 1/1 windows + transoms east of it; 5 east + 8 south parapet arches modelled as arches with both corbel bands and quarter-arch corners; SW brick chimney kept. Footprint/anchor/GERS unchanged; bank/neighbour split in merged outline remains inferred. Rendered SE and compared with NPS photos 1-2 (east front, south/east corner). Status held pending independent re-judge; no new scores claimed.

## Stage 5 independent re-judge (2026-12-31, agent 63b41638-e068-42b4-99e4-042eba3ff1fd)

Scores massing/roof 3.5, openings/bays 3.0, features 3.5, materials 3.5, footprint fit 2.5; mean 3.20; verdict **HELD**; status held, publishable false. Held reason: held: bank/neighbour split in merged footprint inferred (footprint 2.5). Largest discrepancy: Bank/neighbour split inside the merged 13.4x14.4 m footprint is still inferred, so footprint fit is not raised on geometry alone even though the porch now stays inside the outline. South 1/1 windows read as tall multi-pane grids and parapet arches still read partly as crenellation blocks. Full review, regression/detail pass and fixes in JUDGE.md (stage-5 section). Candidate hash-verified equal to `rounds/stage-5.gltf` (`875dcbd4299cd4ea333cdb95558cd18bb9ddc1141cc9475c30cb83ab932988cb`).
