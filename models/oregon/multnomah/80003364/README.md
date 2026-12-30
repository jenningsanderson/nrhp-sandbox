---
nrhp_ref: '80003364'
nrhp_refs_all:
- '80003364'
name: Dooly, Frank E., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2670 NW Lovejoy St.
gers_id: 6689a885-1132-405b-9ee7-3836e634190e
status: finished
publishable: true
held_reason: null
lon: -122.7057906
lat: 45.5291929
eave_height_m: 7.4
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003364.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003364.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003364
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
source_script: pipeline/manual/80003364.py
model_file: models/oregon/multnomah/models-by-gers/6689a885-1132-405b-9ee7-3836e634190e.gltf
index: models/oregon/multnomah/index.yaml
---

# 80003364 — Dooly, Frank E., House

2670 NW Lovejoy St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `6689a885-1132-405b-9ee7-3836e634190e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003364.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003364 — Dooly, Frank E., House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Colonial Revival 2.5st 72.5x29.25ft ~35ft high, gable roof pedimented dormers, front 3 bays corner/intermediate Tuscan pilasters modillion eaves, lap siding painted white, S pavilion sleeping porch N solarium, brick chimneys; photo white formal front dormers shutters

Model: bespoke `pipeline/manual/80003364.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 231 m2, GERS `6689a885-1132-405b-9ee7-3836e634190e`).
Eave 7.4 m, total 11.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
north-end brick chimney pair mass; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/80003364.py`; packet `models/oregon/by-gers/6689a885-1132-405b-9ee7-3836e634190e/model.gltf` +
`metadata.json` (125710 bytes, sha256 864a2061759f…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/80003364-Text.pdf), nomination photos viewed (conflation/oregon/cache/80003364-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: three pedimented dormers added (absent in render2), second documented chimney added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
