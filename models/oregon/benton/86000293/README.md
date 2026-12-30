---
nrhp_ref: '86000293'
nrhp_refs_all:
- '86000293'
name: Kline, Lewis G., Building
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 146 S.W. Second St.
gers_id: 83e15a4a-46d5-4e35-9985-e23a1f656c3f
status: finished
publishable: true
held_reason: null
lon: -123.2605747
lat: 44.56329992
eave_height_m: 8.6
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000293.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000293.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000293
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/86000293.py
model_file: models/oregon/benton/models-by-gers/83e15a4a-46d5-4e35-9985-e23a1f656c3f.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.2605747
  lat: 44.56329992
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000cc86eb07abd05ec02943b00518484640bb91c371aad05ec0345bc3561a48464035e0e297b0d05ec0a9c76c7f1d48464046d50a2eb1d05ec00af0822d1b484640cc86eb07abd05ec02943b00518484640
  bbox:
  - -123.2608142
  - 44.5632331
  - -123.2604031
  - 44.5634002
  index_anchor_offset_m: 3.26
---

# 86000293 — Kline, Lewis G., Building

146 S.W. Second St., Corvallis, Benton County, Oregon.

Status **finished**. GERS `83e15a4a-46d5-4e35-9985-e23a1f656c3f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86000293.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86000293 — Kline, Lewis G., Building (Corvallis)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 2st brick/pressed-metal commercial 100ft long, main facade 3 bays prism transom row display windows metal pilasters, intermediate cornice brackets paterae, 2nd recessed panels, metal entablature bracketed cornice, south 5 windows; photos Madison/2nd corner

Model: bespoke `pipeline/manual/86000293.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 265 m2, GERS `83e15a4a-46d5-4e35-9985-e23a1f656c3f`).
Eave 8.6 m, total 9.5 m, roof `flat`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after
per-building fixes (roof form/centering, feature placement, chimney/dormer
seating, band/porch proportions as applicable). Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Separate reviewer follows;
render3/independent review not done by sculptor.


Files: script `pipeline/manual/86000293.py`; packet `models/oregon/by-gers/83e15a4a-46d5-4e35-9985-e23a1f656c3f/model.gltf` +
`metadata.json` (187437 bytes, sha256 3a13bc0ec5679c54…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).

Regenerated from bespoke `pipeline/manual/86000293.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
