---
nrhp_ref: '84002958'
nrhp_refs_all:
- '84002958'
name: Gray, Capt. J. H. D., House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 1687 Grand Ave.
gers_id: 25bcc3dc-c89b-4c31-8281-74bf095e10e6
status: finished
publishable: true
held_reason: null
lon: -123.824347
lat: 46.1859441
eave_height_m: 6.3
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002958.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002958.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002958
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
source_script: pipeline/manual/84002958.py
model_file: models/oregon/clatsop/models-by-gers/25bcc3dc-c89b-4c31-8281-74bf095e10e6.gltf
index: models/oregon/clatsop/index.yaml
---

# 84002958 — Gray, Capt. J. H. D., House

1687 Grand Ave., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `25bcc3dc-c89b-4c31-8281-74bf095e10e6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002958.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84002958 — Gray, Capt. J. H. D., House (Astoria)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Steamboat Gothic 1880, 2st narrow end north street, cedar channel siding, 4/4 sash corniced frames, symmetrical front flat porch brackets sawn panels chamfered columns extended east veranda, Eastlake gable ornament N/E/W, west bay, center chimney, round window south. Photos north porch/gable, east/southwest

Model: bespoke `pipeline/manual/84002958.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 188 m2, GERS `25bcc3dc-c89b-4c31-8281-74bf095e10e6`).
Eave 6.3 m, total 9.2 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: gable roof scaled 0.90 to footprint.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/84002958.py`; packet `models/oregon/by-gers/25bcc3dc-c89b-4c31-8281-74bf095e10e6/model.gltf` +
`metadata.json` (88876 bytes, sha256 96da1c4ec5db3fb8…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/84002958.py`: flat front porch/veranda was a slab; rebuilt on chamfered columns with upper balcony run and Eastlake gablet. Regenerated; render3 viewed (render3). Verdict: Publishable.
