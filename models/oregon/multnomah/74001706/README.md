---
nrhp_ref: '74001706'
nrhp_refs_all:
- '74001706'
name: Bishop's House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 219-223 SW Stark St.
gers_id: a4f0cd9e-0a35-4678-b3d2-0ce27a40d21a
status: finished
publishable: true
held_reason: null
lon: -122.67393306
lat: 45.52029538
eave_height_m: 13.5
total_height_m: 16.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001706.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001706.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001706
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
source_script: pipeline/manual/74001706.py
model_file: models/oregon/multnomah/models-by-gers/a4f0cd9e-0a35-4678-b3d2-0ce27a40d21a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67393306
  lat: 45.52029538
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000f4d9a61d23ab5ec07d8c5eb296c24640722fd57121ab5ec0847de0cf95c24640fc77d89f1fab5ec06ee0698d9cc246407e22aa4b21ab5ec068efe76f9dc24640f4d9a61d23ab5ec07d8c5eb296c24640
  bbox:
  - -122.6740183
  - 45.5201969
  - -122.6738052
  - 45.5204296
  index_anchor_offset_m: 2.58
---

# 74001706 — Bishop's House

219-223 SW Stark St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a4f0cd9e-0a35-4678-b3d2-0ce27a40d21a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001706.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001706 — Bishop's House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 3st Victorian Gothic 24ft wide south front brick/stucco/cast iron dull yellow, pointed-arch windows pediment verticality, high ceilings; photo south-facing front

Model: bespoke `pipeline/manual/74001706.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 208 m2, GERS `a4f0cd9e-0a35-4678-b3d2-0ce27a40d21a`).
Eave 13.5 m, total 16.8 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: camera showed long brick side, narrow Gothic south front edge-on; camera swung to south front. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/74001706.py`; packet `models/oregon/by-gers/a4f0cd9e-0a35-4678-b3d2-0ce27a40d21a/model.gltf` +
`metadata.json` (339555 bytes, sha256 5a13b42d510b…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: narrow south front lacked large third-storey pedimented pointed-arch window and story bands; tall arched front, pediment gablet and bands added, dull-yellow/blue-green accents.

Regenerated from bespoke `pipeline/manual/74001706.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
