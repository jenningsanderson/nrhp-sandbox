---
nrhp_ref: '84000475'
nrhp_refs_all:
- '84000475'
name: Stratton, C. C., House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 1599 State St.
gers_id: b13bbeb3-719a-47fa-8ef6-095717cd875e
status: finished
publishable: true
held_reason: null
lon: -123.02143679999999
lat: 44.935862400000005
eave_height_m: 6.8
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000475.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000475.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000475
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
source_script: pipeline/manual/84000475.py
model_file: models/oregon/marion/models-by-gers/b13bbeb3-719a-47fa-8ef6-095717cd875e.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.02143679999999
  lat: 44.935862400000005
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000dbf7a8bf5ec15ec01172deffc77746400002d6aa5dc15ec0b58afed0cc7746402861a6ed5fc15ec0f0880ad5cd7746400457790261c15ec01cec4d0cc9774640dbf7a8bf5ec15ec01172deffc7774640
  bbox:
  - -123.021546
  - 44.935791
  - -123.021342
  - 44.935969
  index_anchor_offset_m: 2.08
---

# 84000475 — Stratton, C. C., House

1599 State St., Salem, Marion County, Oregon.

Status **finished**. GERS `b13bbeb3-719a-47fa-8ef6-095717cd875e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84000475.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84000475 — Stratton, C. C., House (Salem)**

Verdict: Publishable (pending separate reviewer)

Source: TEXT-ONLY: digitized Photos PDF contains only interior photos; exterior from Section 7 text only, labelled substitute.

Evidence: TEXT-ONLY: digitized Photos PDF contains only interior photos 10-14, no exterior; 2st balloon-frame south-oriented, truncated pyramidal hip, full-height projecting S/E bays hip roofs 45deg SW bay, modest pedimented entrance porch, paired 1/1 sash Eastlake brackets

Model: bespoke `pipeline/manual/84000475.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 195 m2, GERS `b13bbeb3-719a-47fa-8ef6-095717cd875e`).
Eave 6.8 m, total 10.2 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: truncated pyramidal hip read as gable slab (text-only evidence); ridge raised. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/84000475.py`; packet `models/oregon/by-gers/b13bbeb3-719a-47fa-8ef6-095717cd875e/model.gltf` +
`metadata.json` (99222 bytes, sha256 779a5a561055…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: text-only exterior: truncated pyramidal hip and full-height S/E bays with hip roofs missing; truncated hip overlay, projecting bays and pedimented entrance porch added.

Regenerated from bespoke `pipeline/manual/84000475.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
