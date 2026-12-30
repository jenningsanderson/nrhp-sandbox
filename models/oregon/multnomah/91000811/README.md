---
nrhp_ref: '91000811'
nrhp_refs_all:
- '91000811'
name: Zimmerman--Rudeen House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3425 NE. Beakey St.
gers_id: ef1952f0-4b86-4123-8936-675b68332613
status: finished
publishable: true
held_reason: null
lon: -122.6284445
lat: 45.5473824
eave_height_m: 6.4
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000811.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000811.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000811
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
source_script: pipeline/manual/91000811.py
model_file: models/oregon/multnomah/models-by-gers/ef1952f0-4b86-4123-8936-675b68332613.gltf
index: models/oregon/multnomah/index.yaml
---

# 91000811 — Zimmerman--Rudeen House

3425 NE. Beakey St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `ef1952f0-4b86-4123-8936-675b68332613`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000811.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000811 — Zimmerman--Rudeen House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st Prairie stucco 65x52ft incl porches, low hipped roof overhanging eaves, grouped windows belt courses, 1st porches massive rectangular pillars, massive fireplace chimney, south front; photo south elevation

Model: bespoke `pipeline/manual/91000811.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 283 m2, GERS `ef1952f0-4b86-4123-8936-675b68332613`).
Eave 6.4 m, total 9.6 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: Prairie hip read as flat slab; ridge raised slightly keeping low pitch/overhang. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/91000811.py`; packet `models/oregon/by-gers/ef1952f0-4b86-4123-8936-675b68332613/model.gltf` +
`metadata.json` (132074 bytes, sha256 e75a77f75e22…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: massive front-wing chimney and rectangular porch pillars were undersized; enlarged chimney, pillar porch/porte-cochere and belt courses added.

Regenerated from bespoke `pipeline/manual/91000811.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
