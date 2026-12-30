---
nrhp_ref: '05001057'
nrhp_refs_all:
- '05001057'
name: Cardwell-Holman House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 827 NW 25th Ave.
gers_id: 48fee16b-6db7-4466-a5be-5edf2d9693d5
status: finished
publishable: true
held_reason: null
lon: -122.7029024
lat: 45.5287558
eave_height_m: 7.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05001057.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05001057.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05001057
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
source_script: pipeline/manual/05001057.py
model_file: models/oregon/multnomah/models-by-gers/48fee16b-6db7-4466-a5be-5edf2d9693d5.gltf
index: models/oregon/multnomah/index.yaml
---

# 05001057 — Cardwell-Holman House

827 NW 25th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `48fee16b-6db7-4466-a5be-5edf2d9693d5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05001057.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05001057 — Cardwell-Holman House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st Tudor/Arts&Crafts weatherboard+shingle, hip roof multiple front gables mock half-timber stucco infill, near-symmetrical front, raised terraced lot; photo front

Model: bespoke `pipeline/manual/05001057.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 247 m2, GERS `48fee16b-6db7-4466-a5be-5edf2d9693d5`).
Eave 7.0 m, total 10.8 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: hip shallow, dormers boxy; ridge raised, dormers enlarged. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/05001057.py`; packet `models/oregon/by-gers/48fee16b-6db7-4466-a5be-5edf2d9693d5/model.gltf` +
`metadata.json` (125028 bytes, sha256 5e374a6d83eb…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: multiple front gables with half-timber infill and bracketed entrance porch missing under hip slab; front gablets, half-timber trim and columned porch added.

Regenerated from bespoke `pipeline/manual/05001057.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
