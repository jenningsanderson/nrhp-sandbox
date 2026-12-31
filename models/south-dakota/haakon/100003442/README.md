---
nrhp_ref: '100003442'
name: Haakon County Courthouse
state: south-dakota
county: Haakon
city: Philip
address: 140 Howard Ave.
gers_id: 5ce9c27d-e885-4ef4-bebe-9d4ee818cf84
status: finished
held_reason: "none - stage-5 independent re-judge PASS"
footprint_problem: none
lon: -101.666482875
lat: 44.038857300000004
eave_height_m: 11.2
total_height_m: 12.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100003442.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100003442.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100003442
sculpt: sculpt.py
anchor:
  lon: -101.666482875
  lat: 44.038857300000004
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json candidate 0)
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000cfc941bfa56a59c03795fbd3fc04464074a0e293a96a59c04fd7c9cffc04464020a28790a96a59c0c42055b9f5044640b16b7bbba56a59c0acde86bdf5044640cfc941bfa56a59c03795fbd3fc044640
  bbox:
  - -101.6666002
  - 44.0387489
  - -101.6663655
  - 44.0389657
quality:
  verdict: PASS
  score: 3.50
  footprint_fit: 3.5
  massing_roof: 3.5
  openings_bays: 3.5
  features: 3.5
  materials: 3.5
  held_reason: "none - stage-5 independent re-judge PASS"
  review_status: independent re-judge 63b41638-e068-42b4-99e4-042eba3ff1fd 2026-12-31 (stage 5, see JUDGE.md); stage-3 judge d96617d4-34b4-41bb-b7eb-0d843f071b02
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: true
---

# 100003442 - Haakon County Courthouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; candidate hash-verified equal to `rounds/stage-5.gltf`). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary needed. Status: **held pending re-judge after stage-5 fix** (stage-3 HELD, mean 3.40, independent judge 2026-12-31, see JUDGE.md), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text PDF photos viewed (separate Photos file is a placeholder PNG, not digitized; 20 photos inside Text PDF, west front viewed: tan brick, limestone stepped parapet, projecting entry, paired windows). Section 7: four-story Art Deco, seven-bay west facade, two-story entrance, pilasters, flat roof, stepped parapet, east mirror, N/S five bays. PDFs cache-first in the shared South Dakota NPS cache (`100003442-Text.pdf`, `100003442-Photos.pdf`, extracted text + rendered photo pages viewed 2026-12-31).

## Match decision / footprintProblem evidence

Top candidate 5ce9c27d v2 accepted (point-in-footprint, polygon-overlap 1.00, score 135.4, 18.7x23.9 m; OSM name 'Haakon County Public Library' is a use inside the courthouse, same building). No duplicate GERS. Anchor vertex-mean, unverified. footprintProblem (single value): `none`.

## Stages

1 massing: main mass + stepped-back side bays, flat roof, stepped west parapet. 2 identity: projecting entrances W/E, paired/single windows three floors, chimney, steps. 3 refinement: limestone foundation, pilasters/capitals, frieze bands.

## Palette / heights

Tan brick, Indiana limestone trim/parapet, dark replacement sash. Heights: Overture 10.6 m; eave 11.2 m, parapet top 12.6 m photo-estimated.

## Gaps / unmodelled

Fourth-floor carved panels/inscriptions not lettered; N/S bay rhythm compressed to footprint short ends; memorial/shed on grounds not modelled.

## Judge (2026-12-31, independent, agent d96617d4-34b4-41bb-b7eb-0d843f071b02)

Scores massing/roof 3.5, openings/bays 3.5, features 3.0, materials 3.5, footprint fit 3.5; mean 3.40; verdict **HELD**. Largest discrepancy: The four-story courthouse reads as three stories: the fourth-floor small paired windows/carved panels under the parapet in the west/east photos are missing, leaving a blank brick band with capitals/frieze. North/south elevations are modelled with four evenly spaced bays, whereas Section 7 specifies five bays with a projecting three-bay centre mass. Full review + fixes in JUDGE.md.

## Stage 5 fix round (2026-12-31)

Stage 5 fix (2026-12-31): fourth-floor small paired/single window row added on west/east (with carved panels between capitals below the parapet) and floor heights compressed so the building reads four stories; north/south elevations rebuilt as five bays with the centre three on a projecting centre mass (outer bays recessed to stay inside the footprint), N/S pilasters and carved panels above fourth-floor windows; west parapet thinned to stepped coping + raised inscribed centre panel; entrance quoin/engaged-column panels and capitals added. Footprint/anchor/GERS unchanged. Rendered NW/NE and compared with Section 7 and Text-PDF west/east photos. Status held pending independent re-judge; no new scores claimed.

## Stage 5 independent re-judge (2026-12-31, agent 63b41638-e068-42b4-99e4-042eba3ff1fd)

Scores massing/roof 3.5, openings/bays 3.5, features 3.5, materials 3.5, footprint fit 3.5; mean 3.50; verdict **PASS**; status finished, publishable true. Largest discrepancy: Fourth-floor row and north/south five-bay projecting-centre rhythm now read, meeting the bar. Remaining: roof slab overhangs like an eave instead of a parapet-capped flat roof, limestone foundation/pilaster capitals are muted, entrance window grid is oversize, inscription panels are blank. Full review, regression/detail pass and fixes in JUDGE.md (stage-5 section). Candidate hash-verified equal to `rounds/stage-5.gltf` (`29af7c168b880855280256dcabd09a0f4e0804acb8aa57ec610f7147da02ab9b`).
