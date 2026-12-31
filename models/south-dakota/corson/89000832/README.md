---
nrhp_ref: '89000832'
name: Harding Schoolhouse
state: south-dakota
county: Corson
city: Trail City
address: 5.5 mi. NW of Trail City
gers_id: f7390e64-ec3c-4305-a8e7-458056f562fa
status: held
held_reason: "held: centred placement in oversize footprint inferred (footprint 2.5); oversize south windows/sign placement"
footprint_problem: wrong-shape
lon: -100.833256
lat: 45.5526805
eave_height_m: 3.2
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000832.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000832.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000832
sculpt: sculpt.py
anchor:
  lon: -100.833256
  lat: 45.5526805
  method: footprint-ring-vertex-mean (sculpt origin, never NRHP point)
  verified: false
  footprint_source: overture 2026-12-16.0 (south-dakota-matches-wave1.json candidate 0)
  footprint_version: 4
  footprint_wkb_hex: 01030000000100000005000000e2b19fc5523559c0c826f911bfc646402ee7525c553559c0c826f911bfc646402ee7525c553559c0467c2766bdc64640e2b19fc5523559c0467c2766bdc64640e2b19fc5523559c0c826f911bfc64640
  bbox:
  - -100.833335
  - 45.552655
  - -100.833177
  - 45.552706
quality:
  verdict: HELD
  score: 3.00
  footprint_fit: 2.5
  massing_roof: 3.5
  openings_bays: 3.0
  features: 3.0
  materials: 3.0
  held_reason: "held: centred placement in oversize footprint inferred (footprint 2.5); oversize south windows/sign placement"
  review_status: independent re-judge 63b41638-e068-42b4-99e4-042eba3ff1fd 2026-12-31 (stage 5, see JUDGE.md); stage-3 judge d96617d4-34b4-41bb-b7eb-0d843f071b02
  note: ship everything, quality noted; iterate up to 10 while improving
publishable: false
---

# 89000832 - Harding Schoolhouse

Bespoke sculpting script `sculpt.py` (no arguments, writes `candidate.gltf` beside itself; candidate hash-verified equal to `rounds/stage-5.gltf`). Rendered with `pipeline/manual/render_fit.py` (`render.png`) and visually compared with the nomination photos. No generic generator, no photo textures, no Mapillary needed. Status: **held pending re-judge after stage-5 fix** (stage-3 HELD, mean 2.90, independent judge 2026-12-31, see JUDGE.md), publishable false.

## Evidence (nomination Section 7 read; photos viewed)

Text+Photos fetched (5-p. Photos PDF viewed: south front five windows + west cloakroom door + east chimney; coal shed/outhouse separate east). Section 7: 16x30 ft, classroom+cloakroom, white lap siding, gable asphalt roof, east chimney, south door/windows. PDFs cache-first in the shared South Dakota NPS cache (`89000832-Text.pdf`, `89000832-Photos.pdf`, extracted text + rendered photo pages viewed 2026-12-31).

## Match decision / footprintProblem evidence

Top candidate f7390e64 v4 accepted (3.1 m, score 36.9, sole candidate, 12.3x5.6 m isolated prairie building); rectangle vs shallower cloakroom = wrong-shape, cloakroom modelled shallower inside envelope. Coal shed/outhouse is a separate contributing building east, not in this footprint - flagged, not modelled. No duplicate GERS. Anchor vertex-mean, unverified. footprintProblem (single value): `wrong-shape`.

## Stages

1 massing: classroom gable block + lower west cloakroom gable. 2 identity: five south windows, cloakroom door, west window, east chimney. 3 refinement: foundation, siding lines, eave trim.

## Palette / heights

White lap siding, grey asphalt shingles, brick chimney. Heights photo-estimated: eave 3.2/ridge 5.4 m, cloakroom 2.7/4.2 m.

## Gaps / unmodelled

Cloakroom proportions from photo; north elevation openings not evidenced (none modelled); flagpole/well/pump not modelled.

## Judge (2026-12-31, independent, agent d96617d4-34b4-41bb-b7eb-0d843f071b02)

Scores massing/roof 3.0, openings/bays 3.5, features 2.5, materials 3.0, footprint fit 2.5; mean 2.90; verdict **HELD**. Largest discrepancy: Scale/form: Section 7 gives overall dimensions 16x30 ft (4.9x9.1 m) for classroom + cloakroom, but the model fills the 12.3 m-long footprint (classroom alone ~9.1 m plus cloakroom), so it is roughly a third too long. The east chimney is a full-height black external breast; photos show only a small brick chimney at the east ridge end. Cloakroom south wall is inset, whereas photo 1 shows it essentially flush with the classroom south wall. Full review + fixes in JUDGE.md.

## Stage 5 fix round (2026-12-31)

Stage 5 fix (2026-12-31): rescaled to documented overall 16x30 ft (4.88x9.14 m) centred in the oversize footprint; black full-height external chimney breast removed, small brick chimney at east ridge end only; cloakroom south wall made flush with classroom south wall (inset on north only), five regular south windows and only door on cloakroom south kept, HARDING SCHOOL sign board added on west gable, siding lines lightened so white reads white. Footprint/anchor/GERS unchanged. Rendered SW and compared with NPS photos 1-2 (south front, west/north-west). Status held pending independent re-judge; no new scores claimed.

## Stage 5 independent re-judge (2026-12-31, agent 63b41638-e068-42b4-99e4-042eba3ff1fd)

Scores massing/roof 3.5, openings/bays 3.0, features 3.0, materials 3.0, footprint fit 2.5; mean 3.00; verdict **HELD**; status held, publishable false. Held reason: held: centred placement in oversize footprint inferred (footprint 2.5); oversize south windows/sign placement. Largest discrepancy: Rescale to documented size is correct, but placement centred in the oversize footprint is inferred, so footprint fit is not raised on geometry alone. South windows are oversize/paired-looking vs the five narrower separated windows in photo 1, white siding still reads grey, and the HARDING SCHOOL sign board sits on the cloakroom roof slope rather than the west gable wall. Full review, regression/detail pass and fixes in JUDGE.md (stage-5 section). Candidate hash-verified equal to `rounds/stage-5.gltf` (`72fc08c1ee7a7a7348018f57199202ff26240a5bb9a5d7e7746b00039bba8d5a`).
