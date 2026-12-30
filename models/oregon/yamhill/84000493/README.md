---
nrhp_ref: '84000493'
nrhp_refs_all:
- '84000493'
name: Smith, John T., House
state: oregon
county: Yamhill
county_slug: yamhill
city: Newberg
address: 414 N. College St.
gers_id: 740c53ac-00ad-419a-8aba-87f5c535d1f8
status: finished
publishable: true
held_reason: null
lon: -122.9724745
lat: 45.3033775
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000493.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000493.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000493
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84000493.py
model_file: models/oregon/yamhill/models-by-gers/740c53ac-00ad-419a-8aba-87f5c535d1f8.gltf
index: models/oregon/yamhill/index.yaml
---

# 84000493 — Smith, John T., House

414 N. College St., Newberg, Yamhill County, Oregon.

Status **finished**. GERS `740c53ac-00ad-419a-8aba-87f5c535d1f8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84000493.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84000493 — Smith, John T., House (Newberg)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Queen Anne Cottage 1904, 1.5st frame E-W axis west front College, U porch front within rectangular foundation turned posts, main roof 1:1 pitch gables N/S/E cedar shingles, siding, 2 brick chimneys, tile foundation. Photos west porch/gable chimney, south gable

Model: bespoke `pipeline/manual/84000493.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 151 m2, GERS `740c53ac-00ad-419a-8aba-87f5c535d1f8`).
Eave 4.6 m, total 8.4 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: gable scaled 0.94 and chimneys moved onto ridge.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/84000493.py`; packet `models/oregon/by-gers/740c53ac-00ad-419a-8aba-87f5c535d1f8/model.gltf` +
`metadata.json` (53859 bytes, sha256 95a077f9d13d4f8b…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/84000493.py`: U-shaped front porch within the foundation was one slab; added columned front/side runs and front gablet. Regenerated; render3 viewed (render3). Verdict: Publishable.
