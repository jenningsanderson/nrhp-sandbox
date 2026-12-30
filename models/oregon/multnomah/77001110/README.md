---
nrhp_ref: '77001110'
nrhp_refs_all:
- '77001110'
name: Concord Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 208 SW Stark St.
gers_id: a717f95c-3e9b-4b8e-8f57-1d4e3b1ba6f1
status: finished
publishable: true
held_reason: null
lon: -122.6738622
lat: 45.519931
eave_height_m: 21.0
total_height_m: 21.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001110.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001110.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001110
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/77001110.py
model_file: models/oregon/multnomah/models-by-gers/a717f95c-3e9b-4b8e-8f57-1d4e3b1ba6f1.gltf
index: models/oregon/multnomah/index.yaml
---

# 77001110 — Concord Building

208 SW Stark St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a717f95c-3e9b-4b8e-8f57-1d4e3b1ba6f1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001110.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**77001110 — Concord Building (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 6st Concord Building 50x95ft corner, rust Japanese brick above stone 1st story, 5 bays, center entry bay, flat roof parapet; photo from northeast

Model: bespoke `pipeline/manual/77001110.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 438 m2, GERS `a717f95c-3e9b-4b8e-8f57-1d4e3b1ba6f1`).
Eave 21.0 m, total 21.6 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: stone first story missing (band only at spandrel); stone base band added full first story. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/77001110.py`; packet `models/oregon/by-gers/a717f95c-3e9b-4b8e-8f57-1d4e3b1ba6f1/model.gltf` +
`metadata.json` (343382 bytes, sha256 46d2ce9bf3db…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an overhanging dark slab with no parapet, cornice, pilasters or entry emphasis; inset cap, parapet/cornice bands, front pilasters and arched entry added.

Regenerated from bespoke `pipeline/manual/77001110.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
