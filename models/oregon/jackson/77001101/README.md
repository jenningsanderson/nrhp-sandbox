---
nrhp_ref: '77001101'
nrhp_refs_all:
- '77001101'
name: Carter, H. B., House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 91 Gresham St.
gers_id: 2fdf0d75-3029-419f-849a-22ed88a6a0b8
status: finished
publishable: true
held_reason: null
lon: -122.71056063636364
lat: 42.19300787272727
eave_height_m: 6.6
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001101.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001101.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001101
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
source_script: pipeline/manual/77001101.py
model_file: models/oregon/jackson/models-by-gers/2fdf0d75-3029-419f-849a-22ed88a6a0b8.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71056063636364
  lat: 42.19300787272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 0103000000010000000b0000001a23c8f77bad5ec0d33bcbe2b4184540f0a31af67bad5ec0221395b2b118454069e388b578ad5ec07511f0b5b1184540fea25fb678ad5ec0f717e6a9b31845407b51161978ad5ec08cd7bcaab31845401011ed1978ad5ec0cdee247db518454039bb100679ad5ec0382f4e7cb5184540ce7ae70679ad5ec079324976b61845409e7de5417aad5ec0e4727275b618454009be0e417aad5ec0927a4fe5b41845401a23c8f77bad5ec0d33bcbe2b4184540
  bbox:
  - -122.7106914
  - 42.1929229
  - -122.7104552
  - 42.1930683
  index_anchor_offset_m: 1.25
---

# 77001101 — Carter, H. B., House

91 Gresham St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `2fdf0d75-3029-419f-849a-22ed88a6a0b8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001101.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**77001101 — Carter, H. B., House (Ashland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Queen Anne/Stick 1888, 2.5st raised basement irregular plan, 3-bay L entrance facade east to Gresham, 2st gable-roofed polygonal bay leaded glass sunburst/diagonal stick spandrels fishscale gable casement pent roof brackets, drop siding corner boards 1/1 sash, recessed balconied porch lattice basement Queen Anne posts fishscale railing double doors transom, eyebrow dormer. Photos east bay detail sunburst/fishscale, west rear

Model: bespoke `pipeline/manual/77001101.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 232 m2, GERS `2fdf0d75-3029-419f-849a-22ed88a6a0b8`).
Eave 6.6 m, total 10.4 m, roof `gable_prism`.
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

Files: script `pipeline/manual/77001101.py`; packet `models/oregon/by-gers/2fdf0d75-3029-419f-849a-22ed88a6a0b8/model.gltf` +
`metadata.json` (124184 bytes, sha256 e73948e4227f425f…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/77001101.py`: balconied entrance porch and two-story polygonal bay were a slab/prism; added two-level columned porch and bay cap/gablet. Regenerated; render3 viewed (render3). Verdict: Publishable.
