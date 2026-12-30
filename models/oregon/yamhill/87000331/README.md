---
nrhp_ref: '87000331'
nrhp_refs_all:
- '87000331'
name: Baxter House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 407 Church St.
gers_id: 684c5a38-4f47-4758-a1eb-17b6b0402d35
status: finished
publishable: true
held_reason: null
lon: -123.0794566
lat: 45.2212816
eave_height_m: 4.2
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000331.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000331.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000331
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
source_script: pipeline/manual/87000331.py
model_file: models/oregon/yamhill/models-by-gers/684c5a38-4f47-4758-a1eb-17b6b0402d35.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.0794566
  lat: 45.2212816
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 01030000000100000005000000a73cba1116c55ec058aeb7cd549c4640959d7e5017c55ec088669e5c539c4640484e266e15c55ec0957cec2e509c464043ab933314c55ec065c405a0519c4640a73cba1116c55ec058aeb7cd549c4640
  bbox:
  - -123.079548
  - 45.221197
  - -123.079358
  - 45.221338
  index_anchor_offset_m: 1.59
---

# 87000331 — Baxter House

407 Church St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `684c5a38-4f47-4758-a1eb-17b6b0402d35`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000331.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000331 — Baxter House (Dayton)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1.5st vernacular clapboard 22x40ft+10x14 rear wing, 3-bay front facing SE, medium-pitch gable boxed eaves, 1/1 sash, full front hip porch 4 turned posts; photo front

Model: bespoke `pipeline/manual/87000331.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 108 m2, GERS `684c5a38-4f47-4758-a1eb-17b6b0402d35`).
Eave 4.2 m, total 6.8 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: SE front gable/porch faced away, long side shown; camera to SE 3/4. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/87000331.py`; packet `models/oregon/by-gers/684c5a38-4f47-4758-a1eb-17b6b0402d35/model.gltf` +
`metadata.json` (43907 bytes, sha256 847011494087…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: full front hip porch was a slab on the gable end; four turned-post porch across the front and gable window added.

Regenerated from bespoke `pipeline/manual/87000331.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
