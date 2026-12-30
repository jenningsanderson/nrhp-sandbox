---
nrhp_ref: '78002280'
nrhp_refs_all:
- '78002280'
name: Straight, Hiram A., House
state: oregon
county: Clackamas
county_slug: clackamas
city: Park Place
address: 16000 S. Depot Lane
gers_id: 86ba9139-ca22-49d7-a53c-6d6d142dff27
status: finished
publishable: true
held_reason: null
lon: -122.58351843999999
lat: 45.37460648
eave_height_m: 6.0
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002280.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002280.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002280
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
source_script: pipeline/manual/78002280.py
model_file: models/oregon/clackamas/models-by-gers/86ba9139-ca22-49d7-a53c-6d6d142dff27.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.58351843999999
  lat: 45.37460648
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000f1f3df8357a55ec06b515557f4af4640556efd4f59a55ec077e569aff4af464043a44ba459a55ec02b9c4940f1af4640a98999d857a55ec0200835e8f0af4640f1f3df8357a55ec06b515557f4af4640
  bbox:
  - -122.5835963
  - 45.3745394
  - -122.5834665
  - 45.3746547
  index_anchor_offset_m: 1.46
---

# 78002280 — Straight, Hiram A., House

16000 S. Depot Lane, Park Place, Clackamas County, Oregon.

Status **finished**. GERS `86ba9139-ca22-49d7-a53c-6d6d142dff27`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002280.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002280 — Straight, Hiram A., House (Park Place)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Straight House vernacular Classic Revival 2-story gabled main+attic west front, 1.5-story gabled wing each side, clapboard box construction sandstone foundation, regular 6/6 sash entry+transom, porch balcony above entry; photo west elevation

Model: bespoke `pipeline/manual/78002280.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 102 m2, GERS `86ba9139-ca22-49d7-a53c-6d6d142dff27`).
Eave 6.0 m, total 9.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
balcony/gable underscaled; enlarged balcony band and gablet. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/78002280.py`; packet `models/oregon/by-gers/86ba9139-ca22-49d7-a53c-6d6d142dff27/model.gltf` +
`metadata.json` (83579 bytes, sha256 dfe970cc9da6…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/78002280-Text.pdf), nomination photos viewed (78002280-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: porch narrowed to central entry/balcony, central gabled main volume widened against 1.5-story side wings.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
