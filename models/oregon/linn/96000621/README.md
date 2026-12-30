---
nrhp_ref: '96000621'
nrhp_refs_all:
- '96000621'
name: Baker, Hiram, House
state: oregon
county: Linn
county_slug: linn
city: Lebanon
address: 515 E. Grant St.
gers_id: d6d7014a-1315-4e8b-8b0c-59707c7b3512
status: finished
publishable: true
held_reason: null
lon: -122.89933271428572
lat: 44.538365428571424
eave_height_m: 5.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000621.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000621.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000621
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
source_script: pipeline/manual/96000621.py
model_file: models/oregon/linn/models-by-gers/d6d7014a-1315-4e8b-8b0c-59707c7b3512.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -122.89933271428572
  lat: 44.538365428571424
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000a5f622da8eb95ec0475854c4e94446401650a8a78fb95ec017d4b7cce9444640ce893db48fb95ec0e3fa777de6444640be6c3b6d8db95ec072874d64e644464035b742588db95ec0c345eee9ea444640bd38f1d58eb95ec0643db5faea444640a5f622da8eb95ec0475854c4e9444640
  bbox:
  - -122.899396
  - 44.538281
  - -122.899252
  - 44.538421
  index_anchor_offset_m: 3.53
---

# 96000621 — Baker, Hiram, House

515 E. Grant St., Lebanon, Linn County, Oregon.

Status **finished**. GERS `d6d7014a-1315-4e8b-8b0c-59707c7b3512`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000621.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000621 — Baker, Hiram, House (Lebanon)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1.5st Stick/Eastlake Queen Anne balloon frame central mass cross gables, scroll pediments coupled gable windows, varied cladding; photo front corner

Model: bespoke `pipeline/manual/96000621.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 154 m2, GERS `d6d7014a-1315-4e8b-8b0c-59707c7b3512`).
Eave 5.4 m, total 9.4 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: cross-gable mass read as long barn; ridge raised to Queen Anne pitch. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/96000621.py`; packet `models/oregon/by-gers/d6d7014a-1315-4e8b-8b0c-59707c7b3512/model.gltf` +
`metadata.json` (90570 bytes, sha256 07d4958a5230…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: central hipped-gable front, projecting bays and Eastlake entry porch missing; front gablet, bays and columned porch added.

Regenerated from bespoke `pipeline/manual/96000621.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
