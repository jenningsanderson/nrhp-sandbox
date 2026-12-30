---
nrhp_ref: '98000204'
nrhp_refs_all:
- '98000204'
name: Byberg, Peter, House
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 153 NW Jefferson Pl.
gers_id: d543ad5c-f921-41d2-a325-664b545f563c
status: finished
publishable: true
held_reason: null
lon: -121.3209049
lat: 44.0530745
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000204.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000204.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000204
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
source_script: pipeline/manual/98000204.py
model_file: models/oregon/deschutes/models-by-gers/d543ad5c-f921-41d2-a325-664b545f563c.gltf
index: models/oregon/deschutes/index.yaml
---

# 98000204 — Byberg, Peter, House

153 NW Jefferson Pl., Bend, Deschutes County, Oregon.

Status **finished**. GERS `d543ad5c-f921-41d2-a325-664b545f563c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000204.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**98000204 — Byberg, Peter, House (Bend)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Craftsman Sears bungalow 1916, 1.5st side-gable 26x49ft+8ft porch, tuff stone ground random ashlar black joints, cedar shingles upper/dormers, lava foundation, overhang eaves exposed rafters brackets, wide dormers E/W, SE 19ft square porch battered tuff piers clustered columns pergola, east porch gable entrance. Photos east stone/shingle dormer porch

Model: bespoke `pipeline/manual/98000204.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 207 m2, GERS `d543ad5c-f921-41d2-a325-664b545f563c`).
Eave 4.4 m, total 7.6 m, roof `gable_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: gable scaled 0.90 and east dormer reseated.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/98000204.py`; packet `models/oregon/by-gers/d543ad5c-f921-41d2-a325-664b545f563c/model.gltf` +
`metadata.json` (60201 bytes, sha256 572570de529061c7…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/98000204.py`: tuff-stone ground story, wide dormers and square porch on battered piers were missing; added stone base, columned porch and wide dormer mass. Regenerated; render3 viewed (render3). Verdict: Publishable.
