---
nrhp_ref: '100007531'
name: Bull, William C., House
state: vermont
county: Bennington
city: Bennington
address: 219 Pleasant St.
gers_id: a48b6049-9bdc-4082-8acf-c50f2c0db9bd
status: held
held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; VT nomination text
  only (photo log, no building photos in PDF): hip roof with deck rails, pedimented pavilion, full-width
  porch, 3-sided east bay and fenestrated ell/rear block now read. Remaining: Ionic pilasters, modillion
  cornice and swag friezes are illegible, front windows are sparse hourglass slits, porch triplet columns
  do not read, and the main hip roof is an oversize flat dark slab.'
lon: -73.19257440909091
lat: 42.878899700000005
eave_height_m: 7.4
total_height_m: 10.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100007531.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100007531.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100007531
  substitute: 'Vermont SHPO nomination PDF (NPS pdfhost not digitized): https://outside.vermont.gov/agency/ACCD/ACCD_Web_Docs/_Drupal%207%20ACCD%20Website%20Document%20Library/documents/Historic%20Preservation/Bull%20House%20NR_final%20for%20review.pdf'
quality:
  verdict: HELD
  score: 3.1
  footprint_fit: 3.0
  held_reason: 'below judge pass bar (mean 3.1, verdict HELD); ships with quality noted; VT nomination
    text only (photo log, no building photos in PDF): hip roof with deck rails, pedimented pavilion, full-width
    porch, 3-sided east bay and fenestrated ell/rear block now read. Remaining: Ionic pilasters, modillion
    cornice and swag friezes are illegible, front windows are sparse hourglass slits, porch triplet columns
    do not read, and the main hip roof is an oversize flat dark slab.'
  sculptor_agent: null
  judge_agent: null
  review_status: independent judge (did not sculpt) + fix + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 3.0
footprint_problem: footprint merges main block, ell and rear block
sculpt: sculpt.py
anchor:
  lon: -73.19257440909091
  lat: 42.878899700000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c0000002efe5b6e554c52c0507e41c17b70454065db0eb2514c52c0cd9f257e7b70454053701d88514c52c0f4966192807045401e2f490a514c52c0231bfe8980704540adbb1ef1504c52c0a591859e837045400b5cc3b1534c52c0b7fc76c88370454076b3f5c2534c52c0e1f725d1817045407ccfedca534c52c0060253bc80704540b22a6794534c52c03586efb3807045400b5cc3b1534c52c0c0bd21437d7045405766005e554c52c031314c5c7d7045402efe5b6e554c52c0507e41c17b704540
  bbox:
  - -73.1927143
  - 42.8787687
  - -73.1924403
  - 42.8790217
publishable: false
---

# 100007531 — Bull, William C., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate),
`stage-5.gltf` (fix round, pending re-judge). `candidate.gltf` is identical to
`rounds/stage-5.gltf` (md5 16396980617316b5a357670b2a8ee038), verified by a no-arg `python3 sculpt.py`
run. See JUDGE.md for the stage-3 review and the stage-5 section below.

## Evidence

- c.1901 symmetrical 2-story 3x2-bay Colonial Revival main block, hip roof with deck, central pedimented pavilion, Ionic pilasters, denticulated modillion cornice, swag friezes (VT nomination Sec.7; NPS pdfhost not digitized).
- Full-width hip-roof front porch with triplet columns; east 2-story 3-sided bay; 1-story ell to c.1874 1.5-story gable-front rear block facing Valentine St.

## Match decision

matched score 90, point-in-footprint, 219 Pleasant St. Footprint problem: footprint merges main block, ell and rear block.
Anchor = footprint ring vertex-mean (-73.19257440909091, 42.878899700000005), never the NRHP point.
Eave 7.4m, total 10.3m; Overture height 10.3.

Materials gap/substitute: Vermont SHPO nomination PDF (NPS pdfhost not digitized): https://outside.vermont.gov/agency/ACCD/ACCD_Web_Docs/_Drupal%207%20ACCD%20Website%20Document%20Library/documents/Historic%20Preservation/Bull%20House%20NR_final%20for%20review.pdf

## Stage 5 fix round (pending re-judge)

Independent judge, stage 3: **HELD, mean 2.90/5** (massing_roof 3,
openings_bays 2.5, features 2.5, materials_color 3.5,
footprint_fit 3). Largest discrepancy: VT nomination text only (photo log, no photos in PDF): hip roof with deck, central pedimented pavilion, Ionic pilasters, modillion cornice and swag friezes are absent/slab-like, full-width triplet-column porch is a thin slab, east 3-sided bay is a box, windows are sparse slits, and ell/rear gable-front block is blank.

Stage-5 changes, addressing that discrepancy first (roofs/porches/fenestration/
oversize masses prioritised): Hip roof given its deck with rails; central pavilion made pedimented with entablature and tympanum disc; Ionic pilasters with capitals, modillion cornice band with brackets, and swag-frieze discs on the front; full-width porch given a hipped roof, triplet columns and rails; east bay rebuilt as a true 3-sided prism bay with windows; front/side windows regularised and widened; ell and rear gable-front block fenestrated, with rear entablature, pilasters, door and attic window.

Regression/detail pass vs stage 3: existing regular bay rhythm and openings
retained unless explicitly resized/regularised above; no unevidenced complexity
added (new features are from the nomination evidence / judge discrepancy);
window/porch/roof changes checked for regularity and silhouette against the
evidence. `sculpt.py` is a clean standalone final model (single `build()`, no
stage parameter); `candidate.gltf` verified identical to `rounds/stage-5.gltf`
(md5 16396980617316b5a357670b2a8ee038). **Verdict pending independent re-judge; stage-3 scores above kept,
no new score claimed, status unchanged (held).**
