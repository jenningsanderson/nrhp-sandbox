---
nrhp_ref: '79002047'
nrhp_refs_all:
- '79002047'
name: Young, Benjamin, House and Carriage House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 3652 Duane St.
gers_id: 5aa56e3b-2687-4726-b83f-b8b19641190e
status: finished
publishable: true
held_reason: null
lon: -123.80231779090909
lat: 46.192729445454546
eave_height_m: 9.4
total_height_m: 13.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002047.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002047.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002047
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
source_script: pipeline/manual/79002047.py
model_file: models/oregon/clatsop/models-by-gers/5aa56e3b-2687-4726-b83f-b8b19641190e.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.80231779090909
  lat: 46.192729445454546
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000915b38b558f35ec0fb5dd89aad1847403752b6485af35ec0ad646c8dad1847405bb56b425af35ec019d9df23ac18474036c247695bf35ec0b49da51aac184740010baa575bf35ec08c16fb26a81847402cdbe27558f35ec0fd892540a818474068976f7d58f35ec02631adf2a9184740b6f2374657f35ec0202cbefca9184740866e9b4e57f35ec0b44181d2ab1847408b3f40ad58f35ec090c7c2c6ab184740915b38b558f35ec0fb5dd89aad184740
  bbox:
  - -123.8024543
  - 46.1926316
  - -123.8022018
  - 46.192798
  index_anchor_offset_m: 1.79
---

# 79002047 — Young, Benjamin, House and Carriage House

3652 Duane St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `5aa56e3b-2687-4726-b83f-b8b19641190e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002047.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002047 — Young, Benjamin, House and Carriage House (Astoria)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 3st Queen Anne frame 40x60ft central hip + gable sections, domed turret SW polygonal bay, Eastlake front porch, imbricated shingle gables bullseye window, Stick panels belt/frieze, carriage house separate; photos historic west+south, south porch/turret

Model: bespoke `pipeline/manual/79002047.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 252 m2, GERS `5aa56e3b-2687-4726-b83f-b8b19641190e`).
Eave 9.4 m, total 13.4 m, roof `hip_prism`.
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


Files: script `pipeline/manual/79002047.py`; packet `models/oregon/by-gers/5aa56e3b-2687-4726-b83f-b8b19641190e/model.gltf` +
`metadata.json` (181992 bytes, sha256 92393148c1c8334f…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: central hip slab overshot the Queen Anne block and the domed turret cone rose to 15 m against a 13.4 m total; hip rebuilt footprint-following, turret cap seated at TOTAL.

Regenerated from bespoke `pipeline/manual/79002047.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
