---
nrhp_ref: '93000456'
nrhp_refs_all:
- '93000456'
name: Vaughan, William Hatchette, House
state: oregon
county: Clackamas
county_slug: clackamas
city: Molalla
address: 14900 S. Macksburg Rd.
gers_id: 64beee76-7046-44c8-acd5-9fe041ede3fd
status: held
publishable: false
held_reason: Latest Overture footprint 64beee76 401m2 vs house+wing+garage 247m2, hexagon merges extra
  mass with no delineated historic lobe; exact address identity but footprint-fit 2/5, held pending split/redraw.
lon: -122.5523929
lat: 45.17089
eave_height_m: 6.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000456.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000456.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000456
quality:
  verdict: held
  held_reason: Latest Overture footprint 64beee76 401m2 vs house+wing+garage 247m2, hexagon merges extra
    mass with no delineated historic lobe; exact address identity but footprint-fit 2/5, held pending
    split/redraw.
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 401m2/25x32m oversize vs 38x32ft house +30x24
    rear wing +30x24 garage (247m2 total); merges extra mass, needs rematch | Verdict: HELD after independent
    review.'
sculpt: sculpt.py
source_script: pipeline/manual/93000456.py
model_file: models/oregon/clackamas/models-by-gers/64beee76-7046-44c8-acd5-9fe041ede3fd.gltf
index: models/oregon/clackamas/index.yaml
---

# 93000456 — Vaughan, William Hatchette, House

14900 S. Macksburg Rd., Molalla, Clackamas County, Oregon.

Status **held** — held: Latest Overture footprint 64beee76 401m2 vs house+wing+garage 247m2, hexagon merges extra mass with no delineated historic lobe; exact address identity but footprint-fit 2/5, held pending split/redraw.. GERS `64beee76-7046-44c8-acd5-9fe041ede3fd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000456.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 401m2/25x32m oversize vs 38x32ft house +30x24 rear wing +30x24 garage (247m2 total); merges extra mass, needs rematch | Verdict: HELD after independent review.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000456 — Vaughan, William Hatchette, House (Molalla)**

Verdict: HELD — Footprint 401m2/25x32m oversize vs 38x32ft house +30x24 rear wing +30x24 garage (247m2 total); merges extra mass, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 2.5st Italianate L-plan 38x32ft +1st rear wing, weatherboard, gabled boxed eaves, ornate 1-bay porch+balcony, polygonal bays flanking, paired chimneys; photos front NE + NW

Model: bespoke `pipeline/manual/93000456.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 401 m2, GERS `64beee76-7046-44c8-acd5-9fe041ede3fd`).
Eave 6.6 m, total 9.0 m, roof `hip_prism`.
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
Footprint mismatch: footprint-oversize-merged — held, do not publish as sited; needs rematch.

Files: script `pipeline/manual/93000456.py`; packet `models/oregon/by-gers/64beee76-7046-44c8-acd5-9fe041ede3fd/model.gltf` +
`metadata.json` (145344 bytes, sha256 fdd7610cf37953a7…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: HELD after independent review.
Held reason: Footprint 401m2/25x32m oversize vs 38x32ft house +30x24 rear wing +30x24 garage (247m2 total); merges extra mass, needs rematch.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: gabled Italianate roof was a mis-yawed hip slab overshooting the merged footprint; rebuilt footprint-following gable. Still held for rematch.

Regenerated from bespoke `pipeline/manual/93000456.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
