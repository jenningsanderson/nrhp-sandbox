---
nrhp_ref: '88000097'
nrhp_refs_all:
- '88000097'
name: Landenberger, C. A., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1805 N.W. Glisan St.
gers_id: 28b6a237-b3e7-4647-8b7e-c51e861e1344
status: finished
publishable: true
held_reason: null
lon: -122.6896202
lat: 45.526553
eave_height_m: 6.8
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88000097.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88000097.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88000097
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
source_script: pipeline/manual/88000097.py
model_file: models/oregon/multnomah/models-by-gers/28b6a237-b3e7-4647-8b7e-c51e861e1344.gltf
index: models/oregon/multnomah/index.yaml
---

# 88000097 — Landenberger, C. A., House

1805 N.W. Glisan St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `28b6a237-b3e7-4647-8b7e-c51e861e1344`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/88000097.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**88000097 — Landenberger, C. A., House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Queen Anne 1896, 2.5st frame ashlar base, asymmetrical volumes east high gable polygonal bays paired above, west bellcast gable recessed porch, tertiary 1.5st gable wing, rusticated ashlar base clapboard ground shingle 2nd/gables sawtooth tiers, south front Glisan east bay stained transom balustrade pair windows attic narrow openings bracketed eaves. Photos south/east gables bay stone base shingle upper

Model: bespoke `pipeline/manual/88000097.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 209 m2, GERS `28b6a237-b3e7-4647-8b7e-c51e861e1344`).
Eave 6.8 m, total 10.8 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: gable scaled 0.80.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/88000097.py`; packet `models/oregon/by-gers/28b6a237-b3e7-4647-8b7e-c51e861e1344/model.gltf` +
`metadata.json` (91169 bytes, sha256 51b9344c2420cf22…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/88000097.py`: east high gable/polygonal bays and recessed porch read as one gable slab; added gablet, columned porch and ashlar base band. Regenerated; render3 viewed (render3). Verdict: Publishable.
