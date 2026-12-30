---
nrhp_ref: '81000507'
nrhp_refs_all:
- '81000507'
name: Harding, Benjamin F., House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 1043 High St., SE
gers_id: 25befd04-f2af-4a4e-b1d0-8fd6e615d27a
status: finished
publishable: true
held_reason: null
lon: -123.04135144
lat: 44.930753440000004
eave_height_m: 6.8
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000507.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000507.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000507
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
source_script: pipeline/manual/81000507.py
model_file: models/oregon/marion/models-by-gers/25befd04-f2af-4a4e-b1d0-8fd6e615d27a.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.04135144
  lat: 44.930753440000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000002f62e98da4c25ec08896e1e4237746401c1c36dba6c25ec00b47eb0324774640877368eca6c25ec0a1ca7a7b217746409ab91b9fa4c25ec08a5a9a5b217746402f62e98da4c25ec08896e1e423774640
  bbox:
  - -123.0414382
  - 44.9307055
  - -123.0412936
  - 44.9307866
  index_anchor_offset_m: 1.4
---

# 81000507 — Harding, Benjamin F., House

1043 High St., SE, Salem, Marion County, Oregon.

Status **finished**. GERS `25befd04-f2af-4a4e-b1d0-8fd6e615d27a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000507.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000507 — Harding, Benjamin F., House (Salem)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st vernacular Italianate wood frame square plan+rear ell, hipped roof central brick chimney, weatherboard, elongated 1/1 sash molded caps, hip-roof front porch 4 chamfered posts, twin front doors; photo east+north 1904

Model: bespoke `pipeline/manual/81000507.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 95 m2, GERS `25befd04-f2af-4a4e-b1d0-8fd6e615d27a`).
Eave 6.8 m, total 9.2 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: porch/front read well; brick chimney colour corrected (was wall-coloured). Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/81000507.py`; packet `models/oregon/by-gers/25befd04-f2af-4a4e-b1d0-8fd6e615d27a/model.gltf` +
`metadata.json` (76181 bytes, sha256 b0bedd446bc5…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: hip-roof front porch lacked its four chamfered posts and frieze/shingle bands; porch columns and story bands added.

Regenerated from bespoke `pipeline/manual/81000507.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
