---
nrhp_ref: '10000801'
nrhp_refs_all:
- '10000801'
name: Visitors Information Center
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1020 SW Naito Parkway
gers_id: 1e1fa8f6-194b-44c7-bd9b-3d8e2f7b6a37
status: finished
publishable: true
held_reason: null
lon: -122.6734659
lat: 45.5148942
eave_height_m: 4.6
total_height_m: 7.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/10000801.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/10000801.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/10000801
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/10000801.py
model_file: models/oregon/multnomah/models-by-gers/1e1fa8f6-194b-44c7-bd9b-3d8e2f7b6a37.gltf
index: models/oregon/multnomah/index.yaml
---

# 10000801 — Visitors Information Center

1020 SW Naito Parkway, Portland, Multnomah County, Oregon.

Status **finished**. GERS `1e1fa8f6-194b-44c7-bd9b-3d8e2f7b6a37`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/10000801.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Photos PDF not digitized; embedded exterior photos in Text PDF viewed (embedded-photo, not substitute)
- Pergola/garden shed approximated; pavilion heights from text/photos
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**10000801 — Visitors Information Center (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text PDF with embedded exterior photos viewed; Photos PDF not digitized (placeholder), labelled embedded-photo.

Evidence: Visitors Information Center 1947-48 John Yeon, International/Northwest Regional, low flat-roof painted plywood+glass, west front inset glass window-wall double doors between enclosed volumes diff heights one 2st rest 1st, wood verticals 3ft modules, south glass between pavilions, east 12ft pergola+garden shed, pinwheel pavilions around glass center. Photos PDF not digitized; embedded Text Photos 1-9 exterior viewed west/south/east/pergola

Model: bespoke `pipeline/manual/10000801.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 323 m2, GERS `1e1fa8f6-194b-44c7-bd9b-3d8e2f7b6a37`).
Eave 4.6 m, total 7.0 m, roof `flat_roof`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: two-story pavilion aligned to street grid and reduced.
Renders: render1,
render2.

Gaps: Photos PDF not digitized; embedded exterior photos in Text PDF viewed (embedded-photo, not substitute); Pergola/garden shed approximated; pavilion heights from text/photos; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/10000801.py`; packet `models/oregon/by-gers/1e1fa8f6-194b-44c7-bd9b-3d8e2f7b6a37/model.gltf` +
`metadata.json` (138770 bytes, sha256 172bb0f483e8fe5b…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/10000801.py`: east pergola (embedded Photos 8-9) was a porch slab and west glass window-wall read weakly; added pergola posts/beams and full-height glass band. Regenerated; render3 viewed (render3). Verdict: Publishable.
