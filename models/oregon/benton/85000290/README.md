---
nrhp_ref: '85000290'
nrhp_refs_all:
- '85000290'
name: Fairbanks, J. Leo, House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 316 NW 32nd
gers_id: 2547f853-4f66-4392-81e8-872f1534e476
status: finished
publishable: true
held_reason: null
lon: -123.2870563
lat: 44.5711263
eave_height_m: 4.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000290.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000290.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000290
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
source_script: pipeline/manual/85000290.py
model_file: models/oregon/benton/models-by-gers/2547f853-4f66-4392-81e8-872f1534e476.gltf
index: models/oregon/benton/index.yaml
---

# 85000290 — Fairbanks, J. Leo, House

316 NW 32nd, Corvallis, Benton County, Oregon.

Status **finished**. GERS `2547f853-4f66-4392-81e8-872f1534e476`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000290.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85000290 — Fairbanks, J. Leo, House (Corvallis)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: English Cottage/Tudor 1926, 1.5st irregular square, red rug brick veneer soldier relief rounded arches, half-timbered gable ends/dormers overhanging bays, gable+cross gable asphalt clipped eaves varying eave lines, front entry side gable arched doorway shed sweep, 9/1 sash pairs/ribbons picture bays, center ridge chimney terra cotta pots rear chimney, corbelled wall dormers shed roofs front/south/north inset, porte cochere arched. Photos front half-timber gable/brick, north porte cochere

Model: bespoke `pipeline/manual/85000290.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 175 m2, GERS `2547f853-4f66-4392-81e8-872f1534e476`).
Eave 4.6 m, total 8.8 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: gable scaled 0.82 and shed dormers reseated.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/85000290.py`; packet `models/oregon/by-gers/2547f853-4f66-4392-81e8-872f1534e476/model.gltf` +
`metadata.json` (60365 bytes, sha256 53faabf99eec7b52…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/85000290.py`: half-timbered gable ends, arched entry and porte cochere were missing; added gablet, arch front and side porch run. Regenerated; render3 viewed (render3). Verdict: Publishable.
