---
nrhp_ref: '90000833'
nrhp_refs_all:
- '90000833'
name: King, Charles, House
state: oregon
county: Benton
county_slug: benton
city: Philomath
address: 22930 Harris Rd.
gers_id: d432e023-160e-4885-8bb3-58a3d14c92ee
status: held
publishable: false
held_reason: Footprint 250m2/11-15m vs nomination T house first section 16x28ft + addition (photo modest
  2st); oversize/merges adjacent mass, needs rematch
lon: -123.4605375
lat: 44.579677
eave_height_m: 6.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000833.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000833.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000833
quality:
  verdict: held
  held_reason: Footprint 250m2/11-15m vs nomination T house first section 16x28ft + addition (photo modest
    2st); oversize/merges adjacent mass, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Held — Footprint 250m2/11-15m vs nomination T house first
    section 16x28ft + addition (photo modest 2st); oversize/merges adjacent mass, needs rematch | Verdict:
    held'
sculpt: sculpt.py
source_script: pipeline/manual/90000833.py
model_file: models/oregon/benton/models-by-gers/d432e023-160e-4885-8bb3-58a3d14c92ee.gltf
index: models/oregon/benton/index.yaml
---

# 90000833 — King, Charles, House

22930 Harris Rd., Philomath, Benton County, Oregon.

Status **held** — held: Footprint 250m2/11-15m vs nomination T house first section 16x28ft + addition (photo modest 2st); oversize/merges adjacent mass, needs rematch. GERS `d432e023-160e-4885-8bb3-58a3d14c92ee`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000833.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Footprint 250m2/11-15m vs nomination T house first section 16x28ft + addition (photo modest 2st); oversize/merges adjacent mass, needs rematch; modelled on footprint as held packet, excluded from publishable
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Held — Footprint 250m2/11-15m vs nomination T house first section 16x28ft + addition (photo modest 2st); oversize/merges adjacent mass, needs rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000833 — King, Charles, House (Philomath)**

Verdict: Held — Footprint 250m2/11-15m vs nomination T house first section 16x28ft + addition (photo modest 2st); oversize/merges adjacent mass, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/90000833-Text.pdf`, `90000833-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: Gothic vernacular 2st T two sections first 16x28ft steep gable drop siding, addition kitchen/bedroom, hip porch east 9x6ft, 4/4 sash; photo modest 2st gable porch

Model: bespoke `pipeline/manual/90000833.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 250 m2, GERS `d432e023-160e-4885-8bb3-58a3d14c92ee`).
Eave 6.0 m, total 9.0 m, roof `gable`, floors/opening rows 2.
Features written in script: porch, chim.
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

Files: script `pipeline/manual/90000833.py`; packet `models/oregon/by-gers/d432e023-160e-4885-8bb3-58a3d14c92ee/model.gltf` +
`metadata.json` (124195 bytes, sha256 b8e4a18596f7…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/90000833-Text.pdf`), nomination photos viewed (`90000833-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed: oversize footprint vs T-plan sections; azimuth corrected toward east porch elevation. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
