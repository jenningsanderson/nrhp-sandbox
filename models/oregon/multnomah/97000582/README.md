---
nrhp_ref: '97000582'
nrhp_refs_all:
- '97000582'
name: Barnhart--Wright House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1828 NE. Knott St.
gers_id: 46727f61-8516-4f2e-9533-77ee504a60e4
status: finished
publishable: true
held_reason: null
lon: -122.6466614
lat: 45.5418083
eave_height_m: 7.0
total_height_m: 10.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000582.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000582.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000582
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
source_script: pipeline/manual/97000582.py
model_file: models/oregon/multnomah/models-by-gers/46727f61-8516-4f2e-9533-77ee504a60e4.gltf
index: models/oregon/multnomah/index.yaml
---

# 97000582 — Barnhart--Wright House

1828 NE. Knott St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `46727f61-8516-4f2e-9533-77ee504a60e4`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000582.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000582 — Barnhart--Wright House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: English Arts/Crafts Prairie 1913-14 Bowman, 2.5st main 36x42ft stucco, truncated hip wide eaves asbestos shingles central front shed dormer, north front Knott, shed attachments E/W open porch east breakfast west, central recessed porch classical columns relieving arch loggia enclosed mullioned half-timber spandrel, formal 2/3-part double-hung high upper band. Photos north facade hip/shed dormer/arch porch/loggia

Model: bespoke `pipeline/manual/97000582.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 226 m2, GERS `46727f61-8516-4f2e-9533-77ee504a60e4`).
Eave 7.0 m, total 10.0 m, roof `hip_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: hip scaled 0.84 and central shed dormer reseated.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/97000582.py`; packet `models/oregon/by-gers/46727f61-8516-4f2e-9533-77ee504a60e4/model.gltf` +
`metadata.json` (109446 bytes, sha256 ec264fb10dffbbbb…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/97000582.py`: central recessed porch with relieving arch and loggia above was a slab; added arch front, columns and loggia bay. Regenerated; render3 viewed (render3). Verdict: Publishable.
