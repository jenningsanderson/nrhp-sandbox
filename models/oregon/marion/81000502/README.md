---
nrhp_ref: '81000502'
nrhp_refs_all:
- '81000502'
name: Bents, Frederick, House
state: oregon
county: Marion
county_slug: marion
city: Aurora
address: 22776 Bents Rd., NE
gers_id: 784c7d8e-3ca9-4cd2-a8e8-940ca18a9c29
status: finished
publishable: true
held_reason: null
lon: -122.8085384
lat: 45.2502202
eave_height_m: 6.6
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000502.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000502.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000502
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/81000502.py
model_file: models/oregon/marion/models-by-gers/784c7d8e-3ca9-4cd2-a8e8-940ca18a9c29.gltf
index: models/oregon/marion/index.yaml
---

# 81000502 — Bents, Frederick, House

22776 Bents Rd., NE, Aurora, Marion County, Oregon.

Status **finished**. GERS `784c7d8e-3ca9-4cd2-a8e8-940ca18a9c29`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000502.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000502 — Bents, Frederick, House (Aurora)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1887 Queen Anne 2.5st wood frame + 2st ell, L-plan recessed corner entrance, intersecting pedimented gables, fish-scale shingle gables, projecting bay small border lights, recessed porch pediment turned columns spindle skirt, lunettes; photo W front bay+porch+gable

Model: bespoke `pipeline/manual/81000502.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 266 m2, GERS `784c7d8e-3ca9-4cd2-a8e8-940ca18a9c29`).
Eave 6.6 m, total 10.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
interior brick chimney; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/81000502.py`; packet `models/oregon/by-gers/784c7d8e-3ca9-4cd2-a8e8-940ca18a9c29/model.gltf` +
`metadata.json` (133641 bytes, sha256 8eee2f0dc849…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/81000502-Text.pdf), nomination photos viewed (conflation/oregon/cache/81000502-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: front bay glass reduced to photo bay scale, recessed porch narrowed, pedimented front gable enlarged. Regenerated bespoke script (no procedural generator), render3 saved: render3.
