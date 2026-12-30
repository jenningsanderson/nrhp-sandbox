---
nrhp_ref: '92000082'
nrhp_refs_all:
- '92000082'
name: Weinstein, Clara and Samuel B., House
state: oregon
county: Clackamas
county_slug: clackamas
city: Lake Oswego
address: 16847 SW. Greenbriar Rd.
gers_id: e0526d53-11ec-438c-8931-169406acc76d
status: finished
publishable: true
held_reason: null
lon: -122.70864384
lat: 45.40375854
eave_height_m: 4.8
total_height_m: 9.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000082.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000082.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000082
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
source_script: pipeline/manual/92000082.py
model_file: models/oregon/clackamas/models-by-gers/e0526d53-11ec-438c-8931-169406acc76d.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.70864384
  lat: 45.40375854
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000005b00bfeb58ad5ec0b896242aafb34640426d65d35bad5ec076a15e95b0b34640772167ab5cad5ec0bf171527adb346405b142cc459ad5ec0010ddbbbabb346405b00bfeb58ad5ec0b896242aafb34640
  bbox:
  - -122.7087811
  - 45.4036784
  - -122.7085523
  - 45.4038264
  index_anchor_offset_m: 1.91
---

# 92000082 — Weinstein, Clara and Samuel B., House

16847 SW. Greenbriar Rd., Lake Oswego, Clackamas County, Oregon.

Status **finished**. GERS `e0526d53-11ec-438c-8931-169406acc76d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000082.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92000082 — Weinstein, Clara and Samuel B., House (Lake Oswego)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Weinstein Norman Farmhouse Tudor 1.5-story wood frame concrete foundation half-basement, south front oversized brick chimney left + projecting entry turret cone roof center stucco + small porch right, stucco/clinker brick south, diamond leaded glass, weatherboard upper sides, steep gable; photos south front (garage separate)

Model: bespoke `pipeline/manual/92000082.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 181 m2, GERS `e0526d53-11ec-438c-8931-169406acc76d`).
Eave 4.8 m, total 9.1 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
turret/chimney underscaled; enlarged turret and chimney. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/92000082.py`; packet `models/oregon/by-gers/e0526d53-11ec-438c-8931-169406acc76d/model.gltf` +
`metadata.json` (107055 bytes, sha256 9c1749165128…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/92000082-Text.pdf), nomination photos viewed (92000082-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth to south front; full-width porch narrowed/offset to small kitchen porch right, oversized brick chimney moved to front-left with larger scale, entry turret center retained.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
