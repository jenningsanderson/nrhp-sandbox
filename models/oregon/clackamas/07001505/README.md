---
nrhp_ref: '07001505'
nrhp_refs_all:
- '07001505'
name: Shipley--Cook Farmstead
state: oregon
county: Clackamas
county_slug: clackamas
city: Lake Oswego
address: 18451 SW. Stafford Rd.
gers_id: b09fbef6-3be5-416c-aa1d-527612f39998
status: finished
publishable: true
held_reason: null
lon: -122.6915003
lat: 45.3916819
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07001505.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07001505.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07001505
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
source_script: pipeline/manual/07001505.py
model_file: models/oregon/clackamas/models-by-gers/b09fbef6-3be5-416c-aa1d-527612f39998.gltf
index: models/oregon/clackamas/index.yaml
---

# 07001505 — Shipley--Cook Farmstead

18451 SW. Stafford Rd., Lake Oswego, Clackamas County, Oregon.

Status **finished**. GERS `b09fbef6-3be5-416c-aa1d-527612f39998`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07001505.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**07001505 — Shipley--Cook Farmstead (Lake Oswego)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: c.1862 cross-wing farmhouse 1.5-story, steep intersecting gables asphalt, narrow lap siding, wide frieze/boxed eaves, 3 tall corbelled chimneys, front entrance porch, attached west woodshed/milk room; photos south facade + woodshed

Model: bespoke `pipeline/manual/07001505.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 256 m2, GERS `b09fbef6-3be5-416c-aa1d-527612f39998`).
Eave 4.4 m, total 7.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
cross-gable/porch underscaled; enlarged gablet and porch. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/07001505.py`; packet `models/oregon/by-gers/b09fbef6-3be5-416c-aa1d-527612f39998/model.gltf` +
`metadata.json` (139735 bytes, sha256 0c95fd86f240…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/07001505-Text.pdf), nomination photos viewed (07001505-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: front corrected south->east facade (Sec7 east front, parlor wing); small hip porch narrowed/offset to apex, cross-gable reduced, third tall chimney added; azimuth east.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
