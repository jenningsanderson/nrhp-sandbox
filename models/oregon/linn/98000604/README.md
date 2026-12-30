---
nrhp_ref: '98000604'
nrhp_refs_all:
- '98000604'
name: Perry, E.C., Building
state: oregon
county: Linn
county_slug: linn
city: Scio
address: 38731 N. Main St.
gers_id: 7532b1a5-db79-43c8-b690-5b292ba0a86a
status: finished
publishable: true
held_reason: null
lon: -122.84858614
lat: 44.70486494
eave_height_m: 8.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000604.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000604.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000604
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
source_script: pipeline/manual/98000604.py
model_file: models/oregon/linn/models-by-gers/7532b1a5-db79-43c8-b690-5b292ba0a86a.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -122.84858614
  lat: 44.70486494
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000062bab5f14cb65ec00c59ddea395a46402f7df9ae52b65ec095e0c3db395a4640a6de09ac52b65ec078b9e3a8375a4640d91bc6ee4cb65ec0ef31fdb7375a464062bab5f14cb65ec00c59ddea395a4640
  bbox:
  - -122.8487966
  - 44.7048236
  - -122.8484456
  - 44.7048925
  index_anchor_offset_m: 2.87
---

# 98000604 — Perry, E.C., Building

38731 N. Main St., Scio, Linn County, Oregon.

Status **finished**. GERS `7532b1a5-db79-43c8-b690-5b292ba0a86a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000604.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**98000604 — Perry, E.C., Building (Scio)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 2st brick vernacular Italianate 23x86ft flat roof corbelled cornice, west 3 segmental 2nd bays display windows cast-iron pilasters cant entry awning transom band, south 6 segmental windows painted sign, concrete skim coat; photos west front + south

Model: bespoke `pipeline/manual/98000604.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 207 m2, GERS `7532b1a5-db79-43c8-b690-5b292ba0a86a`).
Eave 8.2 m, total 9.0 m, roof `flat`.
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


Files: script `pipeline/manual/98000604.py`; packet `models/oregon/by-gers/7532b1a5-db79-43c8-b690-5b292ba0a86a/model.gltf` +
`metadata.json` (219688 bytes, sha256 17107fcd0bb65f14…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).

Regenerated from bespoke `pipeline/manual/98000604.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
