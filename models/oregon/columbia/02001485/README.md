---
nrhp_ref: 02001485
nrhp_refs_all:
- 02001485
name: Oregon--American Lumber Company Mill Office
state: oregon
county: Columbia
county_slug: columbia
city: Vernonia
address: 511 East Bridge St.
gers_id: 1dacffa1-4217-4453-83dc-9926db3b02fb
status: finished
publishable: true
held_reason: null
lon: -123.1810188
lat: 45.8572346
eave_height_m: 4.2
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02001485.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02001485.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02001485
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
source_script: pipeline/manual/02001485.py
model_file: models/oregon/columbia/models-by-gers/1dacffa1-4217-4453-83dc-9926db3b02fb.gltf
index: models/oregon/columbia/index.yaml
---

# 02001485 — Oregon--American Lumber Company Mill Office

511 East Bridge St., Vernonia, Columbia County, Oregon.

Status **finished**. GERS `1dacffa1-4217-4453-83dc-9926db3b02fb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/02001485.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**02001485 — Oregon--American Lumber Company Mill Office (Vernonia)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Craftsman Bungalow mill office 1924, 1.5st wood frame L plan 81x77ft, cedar shingle walls dark brown cream trim, cross-gabled asphalt roof wide eaves bargeboards knee braces, board-batten gable ends, deep north front porch 5 square posts pay-window, brick chimneys, additions west/south. Photos north porch/gables, south shingles

Model: bespoke `pipeline/manual/02001485.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 430 m2, GERS `1dacffa1-4217-4453-83dc-9926db3b02fb`).
Eave 4.2 m, total 7.4 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: gable roof scaled 0.80 on L-plan footprint.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/02001485.py`; packet `models/oregon/by-gers/1dacffa1-4217-4453-83dc-9926db3b02fb/model.gltf` +
`metadata.json` (95103 bytes, sha256 ee130ba00a15fc80…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/02001485.py`: cross-gabled L-plan roof was a bounding-box slab and deep north porch a post-less slab; rebuilt footprint-following gable and five-post porch. Regenerated; render3 viewed (render3). Verdict: Publishable.
