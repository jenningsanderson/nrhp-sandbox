---
nrhp_ref: '81000499'
nrhp_refs_all:
- '81000499'
name: Kyle, William, and Sons, Building
state: oregon
county: Lane
county_slug: lane
city: Florence
address: 1297 Bay St.
gers_id: 752130ff-316a-4d6e-899f-ccf1952f501e
status: held
publishable: false
held_reason: Footprint 164m2/6.1x26.5m fragment vs nomination main 90x40ft + warehouse 90x20ft (502m2
  total); only part of building, needs rematch
lon: -124.107075
lat: 43.9665822
eave_height_m: 7.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000499.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000499.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000499
quality:
  verdict: held
  held_reason: Footprint 164m2/6.1x26.5m fragment vs nomination main 90x40ft + warehouse 90x20ft (502m2
    total); only part of building, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-fragment
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held — Footprint 164m2/6.1x26.5m fragment vs nomination main
    90x40ft + warehouse 90x20ft (502m2 total); only part of building, needs rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/81000499.py
model_file: models/oregon/lane/models-by-gers/752130ff-316a-4d6e-899f-ccf1952f501e.gltf
index: models/oregon/lane/index.yaml
---

# 81000499 — Kyle, William, and Sons, Building

1297 Bay St., Florence, Lane County, Oregon.

Status **held** — held: Footprint 164m2/6.1x26.5m fragment vs nomination main 90x40ft + warehouse 90x20ft (502m2 total); only part of building, needs rematch. GERS `752130ff-316a-4d6e-899f-ccf1952f501e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000499.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-fragment

## Gaps

- Footprint 164m2/6.1x26.5m fragment vs nomination main 90x40ft + warehouse 90x20ft (502m2 total); only part of building, needs rematch; modelled on footprint as held packet, excluded from publishable
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Held — Footprint 164m2/6.1x26.5m fragment vs nomination main 90x40ft + warehouse 90x20ft (502m2 total); only part of building, needs rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000499 — Kyle, William, and Sons, Building (Florence)**

Verdict: Held — Footprint 164m2/6.1x26.5m fragment vs nomination main 90x40ft + warehouse 90x20ft (502m2 total); only part of building, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/81000499-Text.pdf`, `81000499-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1901 mercantile 2st main 90x40ft + 1st shed warehouse 90x20ft west, gable/shed false fronts Italianate bracketed cornice, drop siding, shopfronts recessed entries; photo false front storefront

Model: bespoke `pipeline/manual/81000499.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 164 m2, GERS `752130ff-316a-4d6e-899f-ccf1952f501e`).
Eave 7.0 m, total 9.2 m, roof `gable`, floors/opening rows 2.
Features written in script: falsefront, storefront, awning.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was front-edge/render-azimuth choice hiding the principal facade features
(and, where applicable, roof/feature placement noted in script comments).
Render2 after fix: render azimuth corrected to principal front elevation,
feature placement corrected where render1 put it on a long side.
Renders: render1, render2.

Gaps: Secondary elevations/additions simplified to footprint walls + principal
roof mass; fine ornament (brackets, cresting, patterned shingles/brick,
signage) is represented by bands/blocks, not literal detail.
Held packet excluded from publishable; needs rematch/split before publishing. Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/81000499.py`; packet `models/oregon/by-gers/752130ff-316a-4d6e-899f-ccf1952f501e/model.gltf` +
`metadata.json` (105889 bytes, sha256 8486dacb8996…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/81000499-Text.pdf`), nomination photos viewed (`81000499-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed: fragment footprint vs 90x40ft main + 90x20ft warehouse; azimuth corrected to south false-front storefront elevation. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
