---
nrhp_ref: '93000920'
nrhp_refs_all:
- '93000920'
name: Fulton--Taylor House
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: 704 Case St.
gers_id: 49bfbc84-0883-43ed-a235-bd2c58c74744
status: held
publishable: false
held_reason: Footprint only 36m2/8.7x8.4m fragment vs T-plan house front 31x16ft + rear ell 32x16ft (~93m2
  excl porches); needs rematch
lon: -121.1840189
lat: 45.5979158
eave_height_m: 4.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000920.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000920.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000920
quality:
  verdict: held
  held_reason: Footprint only 36m2/8.7x8.4m fragment vs T-plan house front 31x16ft + rear ell 32x16ft
    (~93m2 excl porches); needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-fragment
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — do not publish as sited (pending separate reviewer)'
sculpt: sculpt.py
source_script: pipeline/manual/93000920.py
model_file: models/oregon/wasco/models-by-gers/49bfbc84-0883-43ed-a235-bd2c58c74744.gltf
index: models/oregon/wasco/index.yaml
---

# 93000920 — Fulton--Taylor House

704 Case St., The Dalles, Wasco County, Oregon.

Status **held** — held: Footprint only 36m2/8.7x8.4m fragment vs T-plan house front 31x16ft + rear ell 32x16ft (~93m2 excl porches); needs rematch. GERS `49bfbc84-0883-43ed-a235-bd2c58c74744`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000920.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-fragment

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: HELD — do not publish as sited (pending separate reviewer)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000920 — Fulton--Taylor House (The Dalles)**

Verdict: HELD — do not publish as sited (pending separate reviewer)
Held reason: Footprint only 36m2/8.7x8.4m fragment vs T-plan house front 31x16ft + rear ell 32x16ft (~93m2 excl porches); needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Vernacular Gothic/Craftsman T plan: front west 1.5st 31x16ft side gable 25x7 porch shed dormer, rear 1st ell 32x16 gable side porch south, clapboard transom/sidelights. Photos west front porch/dormer, rear gable/side porch

Model: bespoke `pipeline/manual/93000920.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 36 m2, GERS `49bfbc84-0883-43ed-a235-bd2c58c74744`).
Eave 4.6 m, total 7.8 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: gable scaled 0.94 on fragment footprint (held).
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/93000920.py`; packet `models/oregon/by-gers/49bfbc84-0883-43ed-a235-bd2c58c74744/model.gltf` +
`metadata.json` (35765 bytes, sha256 1845b98547e680a3…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/93000920.py`: west front porch/shed dormer were floating slabs on the fragment footprint; added columned porch and dormer mass. Still held as fragment. Regenerated; render3 viewed (render3). Verdict: HELD — Footprint only 36m2/8.7x8.4m fragment vs T-plan house front 31x16ft + rear ell 32x16ft (~93m2 excl porches); needs rematch.
