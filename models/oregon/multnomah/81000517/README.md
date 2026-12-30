---
nrhp_ref: '81000517'
nrhp_refs_all:
- '81000517'
name: Linnea Hall
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2066 NW Irving St.
gers_id: 1862dfba-1feb-44b2-902d-4c08c2dabfbf
status: finished
publishable: true
held_reason: null
lon: -122.69385115999998
lat: 45.527558500000005
eave_height_m: 9.6
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000517.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000517.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000517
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
source_script: pipeline/manual/81000517.py
model_file: models/oregon/multnomah/models-by-gers/1862dfba-1feb-44b2-902d-4c08c2dabfbf.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69385115999998
  lat: 45.527558500000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000048a9dfe066ac5ec0f55d5b898ac34640f39e14f769ac5ec084ea30708ac34640bed06dd369ac5ec0a63b99c981c3464013db38bd66ac5ec017afc3e281c3464048a9dfe066ac5ec0f55d5b898ac34640
  bbox:
  - -122.6939676
  - 45.5273983
  - -122.6937707
  - 45.5276653
  index_anchor_offset_m: 3.27
---

# 81000517 — Linnea Hall

2066 NW Irving St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `1862dfba-1feb-44b2-902d-4c08c2dabfbf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000517.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000517 — Linnea Hall (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 46x98ft lodge concrete scored-ashlar ground, 2.5st shiplap front, 3 double bays belt cornices, Corinthian pilasters recessed entry stained-glass emblem panel, stepped curvilinear front gable Palladian opening, rear hall lowered after 1929 fire; photo east+north front

Model: bespoke `pipeline/manual/81000517.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 432 m2, GERS `1862dfba-1feb-44b2-902d-4c08c2dabfbf`).
Eave 9.6 m, total 12.2 m, roof `gable_prism`.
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


Files: script `pipeline/manual/81000517.py`; packet `models/oregon/by-gers/1862dfba-1feb-44b2-902d-4c08c2dabfbf/model.gltf` +
`metadata.json` (181935 bytes, sha256 b0fb12ab1d5e8146…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: stepped curvilinear front gable, belt cornices and recessed entry read correctly; long-side upper windows sit below the eave (render2 painter artifact); no geometry change.

Regenerated from bespoke `pipeline/manual/81000517.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
