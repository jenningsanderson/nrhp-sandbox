---
nrhp_ref: 05000638
nrhp_refs_all:
- 05000638
name: Watson--Price Farmstead
state: oregon
county: Benton
county_slug: benton
city: Philomath
address: 23380 Hoskins Rd.
gers_id: 8083e061-9ae9-4fc9-8b8c-495b78f1690b
status: finished
publishable: true
held_reason: null
lon: -123.44750042857143
lat: 44.67264672857143
eave_height_m: 3.7
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000638.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000638.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000638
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
source_script: pipeline/manual/05000638.py
model_file: models/oregon/benton/models-by-gers/8083e061-9ae9-4fc9-8b8c-495b78f1690b.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.44750042857143
  lat: 44.67264672857143
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000f97c3958a4dc5ec02fb8301c195646408e0b62fba4dc5ec017766220195646404029ffffa4dc5ec089c1b28817564640bfc980fda1dc5ec0530a157717564640300f99f2a1dc5ec04bdf104f1b5646401de0ee51a4dc5ec099d87c5c1b564640f97c3958a4dc5ec02fb8301c19564640
  bbox:
  - -123.4475708
  - 44.6725911
  - -123.4473845
  - 44.67271
  index_anchor_offset_m: 4.61
---

# 05000638 — Watson--Price Farmstead

23380 Hoskins Rd., Philomath, Benton County, Oregon.

Status **finished**. GERS `8083e061-9ae9-4fc9-8b8c-495b78f1690b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000638.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05000638 — Watson--Price Farmstead (Philomath)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 1.5st Greek Revival farmhouse 40x34ft near-square, weatherboard, low side-gable comp shingles, symmetrical front recessed center porch 2 square columns, 6/6 sash, ridge chimneys (one removed); barn/outbuildings separate not in footprint; photos HABS front/gable

Model: bespoke `pipeline/manual/05000638.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 166 m2, GERS `8083e061-9ae9-4fc9-8b8c-495b78f1690b`).
Eave 3.7 m, total 6.4 m, roof `gable_prism`.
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


Files: script `pipeline/manual/05000638.py`; packet `models/oregon/by-gers/8083e061-9ae9-4fc9-8b8c-495b78f1690b/model.gltf` +
`metadata.json` (56755 bytes, sha256 bd7300387d7e3306…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: low side-gable prism covered only part of the 40x34 ft farmhouse footprint; rebuilt footprint-following side gable.

Regenerated from bespoke `pipeline/manual/05000638.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
