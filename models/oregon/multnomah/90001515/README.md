---
nrhp_ref: '90001515'
nrhp_refs_all:
- '90001515'
name: Seitz, Maurice, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1495 SW Clifton St.
gers_id: c122f364-9c6a-423f-80c5-d1d4d829327b
status: finished
publishable: true
held_reason: null
lon: -122.6925076
lat: 45.5108038
eave_height_m: 6.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001515.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001515.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001515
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
source_script: pipeline/manual/90001515.py
model_file: models/oregon/multnomah/models-by-gers/c122f364-9c6a-423f-80c5-d1d4d829327b.gltf
index: models/oregon/multnomah/index.yaml
---

# 90001515 — Seitz, Maurice, House

1495 SW Clifton St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `c122f364-9c6a-423f-80c5-d1d4d829327b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001515.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001515 — Seitz, Maurice, House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Tudor 1925, rectangular front/side wings 2.5st, hipped-gable roof swept eaves wood shingles, stucco 1st/shingles 2nd, half-timbering, eyebrow dormer front stair window, west main facade series volumes, Tudor arch recessed porch, stucco chimney south of entrance, projecting arched leaded window north of door, garage/breezeway later north. Photos west front steep roofs/chimney, north/east wings

Model: bespoke `pipeline/manual/90001515.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 252 m2, GERS `c122f364-9c6a-423f-80c5-d1d4d829327b`).
Eave 6.4 m, total 10.2 m, roof `hip_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: roof changed to hip scale 0.88 after single-slope render1.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/90001515.py`; packet `models/oregon/by-gers/c122f364-9c6a-423f-80c5-d1d4d829327b/model.gltf` +
`metadata.json` (274268 bytes, sha256 1b17860e4482664a…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/90001515.py`: hip prism over the full 20x19m bounding box read as a flat slab overshooting the wings; rebuilt footprint-following hip and added Tudor-arch recessed porch. Regenerated; render3 viewed (render3). Verdict: Publishable.
