---
nrhp_ref: '13000483'
nrhp_refs_all:
- '13000483'
name: Lamson Ranch
state: oregon
county: Yamhill
county_slug: yamhill
city: Willamina
address: 37845 SW. Dent Rd.
gers_id: 03fdb4aa-db9f-4511-96fc-d12966571659
status: held
publishable: false
held_reason: Footprint 259m2 long rectangle 24.1x11.3m height2.1m does not match Gothic Revival main house
  photo/plan; likely barn/other ranch building in 6-feature ensemble; needs rematch
lon: -123.5050345
lat: 45.0802845
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000483.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000483.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000483
quality:
  verdict: held
  held_reason: Footprint 259m2 long rectangle 24.1x11.3m height2.1m does not match Gothic Revival main
    house photo/plan; likely barn/other ranch building in 6-feature ensemble; needs rematch
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/13000483.py
model_file: models/oregon/yamhill/models-by-gers/03fdb4aa-db9f-4511-96fc-d12966571659.gltf
index: models/oregon/yamhill/index.yaml
---

# 13000483 — Lamson Ranch

37845 SW. Dent Rd., Willamina, Yamhill County, Oregon.

Status **held** — held: Footprint 259m2 long rectangle 24.1x11.3m height2.1m does not match Gothic Revival main house photo/plan; likely barn/other ranch building in 6-feature ensemble; needs rematch. GERS `03fdb4aa-db9f-4511-96fc-d12966571659`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000483.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 259m2 long rectangle 24.1x11.3m height2.1m does not match Gothic Revival main house photo/plan; likely barn/other ranch building in 6-feature ensemble; needs rematch

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**13000483 — Lamson Ranch (Willamina)**

Verdict: Held for rematch
Held reason: Footprint 259m2 long rectangle 24.1x11.3m height2.1m does not match Gothic Revival main house photo/plan; likely barn/other ranch building in 6-feature ensemble; needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Photos embedded in Text PDF (Photos PDF is stub).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Lamson Ranch ensemble: 1880-83 Gothic Revival box-constructed main residence, c1850 hewn-frame barn+silo, worker residence, outhouse/orchard; photo weathered cross-gabled house + barn interior trusses

Model: bespoke `pipeline/manual/13000483.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 259 m2, GERS `03fdb4aa-db9f-4511-96fc-d12966571659`).
Eave 5.2 m, total 8.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
brick chimney; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor. HELD packet excluded from manifest by coordinator.

Files: script `pipeline/manual/13000483.py`; packet `models/oregon/by-gers/03fdb4aa-db9f-4511-96fc-d12966571659/model.gltf` +
`metadata.json` (121190 bytes, sha256 a0767a9296ae…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/13000483-Text.pdf), embedded exterior photos in Text PDF viewed (Photos PDF is stub), render2 compared, render3 saved.
Largest discrepancy fix: held confirmed (identity/plan unresolved in 6-feature ensemble, not promoted); wall weathered, porch/gable reduced to photo scale. Regenerated bespoke script (no procedural generator), render3 saved: render3.
