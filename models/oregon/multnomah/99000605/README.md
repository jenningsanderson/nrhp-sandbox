---
nrhp_ref: '99000605'
nrhp_refs_all:
- '99000605'
name: Holden, William B., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 6347 SE Yamhill
gers_id: 8430ea6d-96f7-4547-9dc4-bab00aa8f271
status: finished
publishable: true
held_reason: null
lon: -122.5992954
lat: 45.5149511
eave_height_m: 5.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000605.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000605.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000605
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
source_script: pipeline/manual/99000605.py
model_file: models/oregon/multnomah/models-by-gers/8430ea6d-96f7-4547-9dc4-bab00aa8f271.gltf
index: models/oregon/multnomah/index.yaml
---

# 99000605 — Holden, William B., House

6347 SE Yamhill, Portland, Multnomah County, Oregon.

Status **finished**. GERS `8430ea6d-96f7-4547-9dc4-bab00aa8f271`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000605.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000605 — Holden, William B., House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Tudor Revival 1929, large 1.5st asymmetrical, brick 1st/cedar batten-beveled 2nd, multi-gabled steep composition roof intersecting projecting gables, red brick fluted chimney central, east main entry shed porch timber, oculus, stone 3-part banded window dormer, garage secondary gable. Photos south/east steep gables oculus

Model: bespoke `pipeline/manual/99000605.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 242 m2, GERS `8430ea6d-96f7-4547-9dc4-bab00aa8f271`).
Eave 5.0 m, total 9.4 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: gable ridge direction corrected to long axis.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/99000605.py`; packet `models/oregon/by-gers/8430ea6d-96f7-4547-9dc4-bab00aa8f271/model.gltf` +
`metadata.json` (118999 bytes, sha256 5f89298fe4a1a2d1…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/99000605.py`: single gable missed the intersecting projecting gables, oculus and brick first story; added cross-gablet, oculus and brick base band. Regenerated; render3 viewed (render3). Verdict: Publishable.
