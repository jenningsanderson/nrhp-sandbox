---
nrhp_ref: '13000570'
name: Inland Theater
state: south-dakota
county: Bennett
city: Martin
address: 306 Main
gers_id: 530ee137-3054-4c4d-849d-ef46e5a6289f
status: held
held_reason: "held: centred placement in too-big footprint inferred/unverified (footprint 2.5); roof colour regression"
footprint_problem: too-big
lon: -101.73590215
lat: 43.175374575
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000570.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000570.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000570
sculpt: sculpt.py
anchor:
  lon: -101.73590215
  lat: 43.175374575
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json candidate 2)
  footprint_version: 1
  footprint_wkb_hex: 01030000000100000005000000e83c19d2176f59c0118dee2076964540c90391451a6f59c0e70d411f76964540466a90381a6f59c097416b346f96454065a318c5176f59c0fd7ca53d6f964540e83c19d2176f59c0118dee2076964540
  bbox:
  - -101.7359785
  - 43.1752687
  - -101.7358258
  - 43.17548
quality:
  verdict: HELD
  score: 3.10
  footprint_fit: 2.5
  massing_roof: 3.5
  openings_bays: 3.0
  features: 3.5
  materials: 3.0
  held_reason: "held: centred placement in too-big footprint inferred/unverified (footprint 2.5); roof colour regression"
  review_status: independent re-judge 63b41638-e068-42b4-99e4-042eba3ff1fd 2026-12-31 (stage 5, see JUDGE.md); stage-3 judge d96617d4-34b4-41bb-b7eb-0d843f071b02
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 13000570 - Inland Theater

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; candidate hash-verified equal to `rounds/stage-5.gltf`). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary needed. Status: **held pending re-judge after stage-5 fix** (stage-3 HELD, mean 2.90, independent judge 2026-12-31, see JUDGE.md), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos in NPS cache (Photos PDF 1 p.; exterior/interior photos inside 42-p. Text PDF, viewed: ticket booth/paired doors, blond brick). Section 7: 306 Main, north side midblock between 3rd/4th, 80x31 ft, Art Deco, marquee/ticket booth/poster boards/two tall windows/brick motifs/INLAND sign, stucco rear, corner rear exits. PDFs cache-first in the shared South Dakota NPS cache (`13000570-Text.pdf`, `13000570-Photos.pdf`, extracted text + rendered photo pages viewed 2026-12-31).

## Match decision / footprintProblem evidence

REASSIGNED: top candidate 65619fa7 (10.1x10.0 m, 13 m from NRHP point) rejected - square, cannot be an 80-ft theater. Candidate 2, 530ee137 v1, is OSM-named 'Inland Theater', 12.2x23.3 m N-S (depth matches 80 ft; width exceeds documented 31 ft, hence too-big), 206 m south of the NRHP point, which is treated as a locator error. No duplicate GERS among wave-1 top candidates. Anchor = footprint ring vertex-mean, unverified. footprintProblem (single value): `too-big`.

## Stages

1 massing: centred 9.4 m-wide blond-brick block, flat roof, stepped south parapet. 2 identity: ticket booth, paired doors, poster boards, tall windows, triangular marquee, INLAND blade sign, rear exits. 3 refinement: vertical brick motifs, foundation, marquee fascia/rods.

## Palette / heights

Blond brick, dark synthetic flat roof, red/white/blue marquee+sign (accent red), stone/concrete trim. Heights photo-estimated: parapet 7.0-7.95 m, sign top 9.8 m.

## Gaps / unmodelled

Facade width modelled at documented 9.4 m inside wider footprint; sign lettering not modelled; side elevations party walls, no openings evidenced.

## Judge (2026-12-31, independent, agent d96617d4-34b4-41bb-b7eb-0d843f071b02)

Scores massing/roof 3.5, openings/bays 3.0, features 2.5, materials 3.0, footprint fit 2.5; mean 2.90; verdict **HELD**. Largest discrepancy: The identity features do not read as documented: the INLAND blade is a plain dark-red post with a block cap (chimney-like at every azimuth, no lettering/white-blue sign boards), and the triangular marquee is a solid dark slab with no white sign boards. The documented 9.4 m-wide block is centred by guess inside the 12.2 m-wide too-big footprint, so party-wall placement is unverified. Full review + fixes in JUDGE.md.

## Stage 5 fix round (2026-12-31)

Stage 5 fix (2026-12-31, addressing judge largest discrepancy): marquee rebuilt with white sign boards on both slanted sides, red cap/fascia and blue tip panel; INLAND blade rebuilt thin/projecting with red frame, white inset panels both faces and stacked blue letter blocks, support rods/brackets; poster boards given brick soldier-course surrounds clear of the tall windows, brick (not trim) vertical motifs, ticket-booth glazing/sidelights over wood base, stucco rear differentiated from blond-brick facade. Footprint/anchor/GERS unchanged; centred placement in the too-big footprint remains unverified. Rendered (SE/SW) and compared with Section 7 (Photos PDF not digitized; Text-PDF photos interior/booth). Status held pending independent re-judge; no new scores claimed.

## Stage 5 independent re-judge (2026-12-31, agent 63b41638-e068-42b4-99e4-042eba3ff1fd)

Scores massing/roof 3.5, openings/bays 3.0, features 3.5, materials 3.0, footprint fit 2.5; mean 3.10; verdict **HELD**; status held, publishable false. Held reason: held: centred placement in too-big footprint inferred/unverified (footprint 2.5); roof colour regression. Largest discrepancy: Placement remains inferred: the documented-width block is centred in a too-big 12.2 m-wide reassigned footprint with no Main St frontage/neighbour evidence, so footprint fit is not raised on geometry alone. The flat roof also now reads tan/blond rather than dark synthetic (stage 3 had it dark), a materials regression. Full review, regression/detail pass and fixes in JUDGE.md (stage-5 section). Candidate hash-verified equal to `rounds/stage-5.gltf` (`0245efd859a41ee6e2704e1a95096d8ec48cd2d7d22b41fa1b161477990362c7`).
