---
nrhp_ref: '75001586'
nrhp_refs_all:
- '75001586'
name: Monteith,Thomas and Walter,House
state: oregon
county: Linn
county_slug: linn
city: Albany
address: 518 W. 2nd Ave.
gers_id: abe53cc7-fd63-479d-88ff-148c05a54de8
status: finished
publishable: true
held_reason: null
lon: -123.1103228
lat: 44.6358386
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001586.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001586.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001586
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
source_script: pipeline/manual/75001586.py
model_file: models/oregon/linn/models-by-gers/abe53cc7-fd63-479d-88ff-148c05a54de8.gltf
index: models/oregon/linn/index.yaml
---

# 75001586 — Monteith,Thomas and Walter,House

518 W. 2nd Ave., Albany, Linn County, Oregon.

Status **finished**. GERS `abe53cc7-fd63-479d-88ff-148c05a54de8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/75001586.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**75001586 — Monteith,Thomas and Walter,House (Albany)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1850 Monteith House 2-story frame, conservative pre-Classic Revival bold eave detail, wood siding, gable roof, 5-bay front small central portico in photos, full-length 2-story porch type noted in text; photos front

Model: bespoke `pipeline/manual/75001586.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 152 m2, GERS `abe53cc7-fd63-479d-88ff-148c05a54de8`).
Eave 6.4 m, total 9.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
portico underscaled; enlarged porch. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/75001586.py`; packet `models/oregon/by-gers/abe53cc7-fd63-479d-88ff-148c05a54de8/model.gltf` +
`metadata.json` (107322 bytes, sha256 49b57b6c67c7…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/75001586-Text.pdf), nomination photos viewed (75001586-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: full-width porch slab narrowed to small central portico in photos (2-story porch removed per Sec7), added chimney removed (original chimneys removed).
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
