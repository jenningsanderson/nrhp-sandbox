---
nrhp_ref: '91000042'
nrhp_refs_all:
- '91000042'
name: Gates, C. E. "Pop", House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 1307 Queen Anne Ave.
gers_id: ba969b25-d18e-4b2c-ad03-19e354ee79b3
status: finished
publishable: true
held_reason: null
lon: -122.85616841111111
lat: 42.330590566666665
eave_height_m: 4.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000042.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000042.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000042
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/91000042.py
model_file: models/oregon/jackson/models-by-gers/ba969b25-d18e-4b2c-ad03-19e354ee79b3.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.85616841111111
  lat: 42.330590566666665
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000211917b3cab65ec0a1528083512a454063da92b0cab65ec0e82c584f522a4540262fd747ccb65ec077e73f5a522a4540e56d5b4accb65ec01ed08888512a4540ea6fae06cdb65ec09b4d918d512a45406d09af13cdb65ec00858ab764d2a454069554b3acab65ec0146289624d2a4540b01bb62dcab65ec04d542580512a4540211917b3cab65ec0a1528083512a4540
  bbox:
  - -122.8562669
  - 42.3304866
  - -122.85609
  - 42.3306382
  index_anchor_offset_m: 4.49
---

# 91000042 — Gates, C. E. "Pop", House

1307 Queen Anne Ave., Medford, Jackson County, Oregon.

Status **finished**. GERS `ba969b25-d18e-4b2c-ad03-19e354ee79b3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000042.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000042 — Gates, C. E. "Pop", House (Medford)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/91000042-Text.pdf`, `91000042-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1920 Dutch Colonial 1.5st rectangular, steep gambrel wood shingle, front gambrel dormer/porch, shingle walls banded, full-width porch 4 pillars, rough brick chimney; photo gambrel/porch

Model: bespoke `pipeline/manual/91000042.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 221 m2, GERS `ba969b25-d18e-4b2c-ad03-19e354ee79b3`).
Eave 4.2 m, total 8.4 m, roof `gambrel`, floors/opening rows 2.
Features written in script: porch, chim, gablet.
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
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/91000042.py`; packet `models/oregon/by-gers/ba969b25-d18e-4b2c-ad03-19e354ee79b3/model.gltf` +
`metadata.json` (105490 bytes, sha256 e4119e0ec666…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/91000042-Text.pdf`), nomination photos viewed (`91000042-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: gambrel end filled render, walls same colour as roof and front porch/gambrel dormer invisible; wall shingles lightened vs roof, azimuth to south front elevation, porch deepened. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
