---
nrhp_ref: '85000144'
nrhp_refs_all:
- '85000144'
name: Silcox Hut
state: oregon
county: Clackamas
county_slug: clackamas
city: Timberline Lodge
address: Timberline Rd.
gers_id: cf5fc36d-e893-49f9-b84d-fdc839f7ce82
status: held
publishable: false
held_reason: Footprint 339m2 oversize vs 60x27ft hut (150m2 max); merges terrace/extra mass, modelled
  on footprint, needs rematch
lon: -121.7094854
lat: 45.3446261
eave_height_m: 3.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85000144.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85000144.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85000144
quality:
  verdict: held
  held_reason: Footprint 339m2 oversize vs 60x27ft hut (150m2 max); merges terrace/extra mass, modelled
    on footprint, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize-merged
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 339m2 oversize vs 60x27ft hut (150m2 max);
    merges terrace/extra mass, modelled on footprint, needs rematch | Verdict: Held for rematch after
    independent review.'
sculpt: sculpt.py
source_script: pipeline/manual/85000144.py
model_file: models/oregon/clackamas/models-by-gers/cf5fc36d-e893-49f9-b84d-fdc839f7ce82.gltf
index: models/oregon/clackamas/index.yaml
---

# 85000144 — Silcox Hut

Timberline Rd., Timberline Lodge, Clackamas County, Oregon.

Status **held** — held: Footprint 339m2 oversize vs 60x27ft hut (150m2 max); merges terrace/extra mass, modelled on footprint, needs rematch. GERS `cf5fc36d-e893-49f9-b84d-fdc839f7ce82`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85000144.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize-merged

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 339m2 oversize vs 60x27ft hut (150m2 max); merges terrace/extra mass, modelled on footprint, needs rematch | Verdict: Held for rematch after independent review.

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85000144 — Silcox Hut (Timberline Lodge)**

Verdict: HELD — Footprint 339m2 oversize vs 60x27ft hut (150m2 max); merges terrace/extra mass, modelled on footprint, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Rustic stone/timber hut 60x27ft L-plan E-W main + south wing, 1st body 2st loft foot, rough local stone walls, high cedar-shingle gable heavy timbers; photo from south Mt Hood background

Model: bespoke `pipeline/manual/85000144.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 339 m2, GERS `cf5fc36d-e893-49f9-b84d-fdc839f7ce82`).
Eave 3.6 m, total 7.8 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: high stone hut gable read as low slab over held oversize footprint; ridge raised, held retained. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/85000144.py`; packet `models/oregon/by-gers/cf5fc36d-e893-49f9-b84d-fdc839f7ce82/model.gltf` +
`metadata.json` (65856 bytes, sha256 f7999d07c11f…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Held for rematch after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: held stone hut read as low L mass; steep gable overlay, rough-stone walls and two stone chimneys added (still held, oversize footprint).

Regenerated from bespoke `pipeline/manual/85000144.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
