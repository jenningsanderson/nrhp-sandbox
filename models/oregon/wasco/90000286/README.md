---
nrhp_ref: '90000286'
nrhp_refs_all:
- '90000286'
name: Mosier, Jefferson, House
state: oregon
county: Wasco
county_slug: wasco
city: Mosier
address: 704 3rd Ave.
gers_id: c3b0148a-3786-4094-b263-a83731315330
status: finished
publishable: true
held_reason: null
lon: -121.3951568
lat: 45.6822746
eave_height_m: 5.0
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000286.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000286.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000286
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/90000286.py
model_file: models/oregon/wasco/models-by-gers/c3b0148a-3786-4094-b263-a83731315330.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -121.3951568
  lat: 45.6822746
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000052baf42f49595ec07cd2890453d74640e02c25cb49595ec0c1e270e657d746403ee76ed74b595ec08ca19c6857d74640b0743e3c4b595ec04791b58652d7464052baf42f49595ec07cd2890453d74640
  bbox:
  - -121.395254
  - 45.682206
  - -121.395092
  - 45.68237
  index_anchor_offset_m: 1.94
---

# 90000286 — Mosier, Jefferson, House

704 3rd Ave., Mosier, Wasco County, Oregon.

Status **finished**. GERS `c3b0148a-3786-4094-b263-a83731315330`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000286.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000286 — Mosier, Jefferson, House (Mosier)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Jefferson Mosier Queen Anne 1.5-story cross plan 32x50ft intersecting gables+rear hip, offset NW tower, wraparound porch Eastlake spindled frieze/turned posts, shiplap+fishscale/diamond shingles, pedimented gables diamond windows; photos front/west

Model: bespoke `pipeline/manual/90000286.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 166 m2, GERS `c3b0148a-3786-4094-b263-a83731315330`).
Eave 5.0 m, total 9.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
tower/porch underscaled; enlarged turret and wraparound porch. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/90000286.py`; packet `models/oregon/by-gers/c3b0148a-3786-4094-b263-a83731315330/model.gltf` +
`metadata.json` (104624 bytes, sha256 9b969d8d7bfc…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/90000286-Text.pdf), nomination photos viewed (90000286-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth to north front; offset tower moved NE->NW corner per Sec7, wraparound porch widened with more posts.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
