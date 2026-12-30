---
nrhp_ref: '90001597'
nrhp_refs_all:
- '90001597'
name: Peters, A. V., House
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 1611 Lincoln St.
gers_id: 651c6ad9-78d2-441a-982d-0adb0aa1d259
status: finished
publishable: true
held_reason: null
lon: -123.09676901818183
lat: 44.042128627272724
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001597.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001597.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001597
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
source_script: pipeline/manual/90001597.py
model_file: models/oregon/lane/models-by-gers/651c6ad9-78d2-441a-982d-0adb0aa1d259.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09676901818183
  lat: 44.042128627272724
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000001060ec1832c65ec0436271ee6505464028fede5c32c65ec0d82148ef65054640e63c635f32c65ec08ba4dde8630546404ba6af8c32c65ec02064b4e9630546400ae5338f32c65ec0e6513b0d62054640ac2aea8230c65ec069d432086205464082ab3c8130c65ec08010c9906305464053ce177b2fc65ec0c1d1448e6305464000d0bc772fc65ec08a84002a660546404600811832c65ec03181b630660546401060ec1832c65ec0436271ee65054640
  bbox:
  - -123.0968359
  - 44.0420542
  - -123.0966472
  - 44.0421811
  index_anchor_offset_m: 3.06
---

# 90001597 — Peters, A. V., House

1611 Lincoln St., Eugene, Lane County, Oregon.

Status **finished**. GERS `651c6ad9-78d2-441a-982d-0adb0aa1d259`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001597.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001597 — Peters, A. V., House (Eugene)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Rural Gothic 1869-72 moved 1912, 1.5st vertical board-batten, asymmetrical corner fronts, cross gables curved rake brackets N/W, shed kitchen north, SW bay 3 sash, front veranda quarter-hip trellis supports, tall 2/2 bracketed hoods, shed dormer front +2 south, carriage house separate NE. Photos porch trellis, steep gables

Model: bespoke `pipeline/manual/90001597.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 177 m2, GERS `651c6ad9-78d2-441a-982d-0adb0aa1d259`).
Eave 4.6 m, total 8.4 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: gable scaled 0.92.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/90001597.py`; packet `models/oregon/by-gers/651c6ad9-78d2-441a-982d-0adb0aa1d259/model.gltf` +
`metadata.json` (58468 bytes, sha256 d30b6a8a8f44c67f…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/90001597.py`: quarter-hip veranda on trellis supports and SW bay were a slab; added columned veranda, bay and cross-gablet. Regenerated; render3 viewed (render3). Verdict: Publishable.
