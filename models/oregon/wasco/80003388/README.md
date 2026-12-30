---
nrhp_ref: '80003388'
nrhp_refs_all:
- '80003388'
name: Moody, Malcolm A., House
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: 300 W. 13th St.
gers_id: b2c8f278-8d02-495b-ba75-c6dcde2e6dc8
status: finished
publishable: true
held_reason: null
lon: -121.1936293
lat: 45.59645342
eave_height_m: 3.4
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003388.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003388.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003388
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
source_script: pipeline/manual/80003388.py
model_file: models/oregon/wasco/models-by-gers/b2c8f278-8d02-495b-ba75-c6dcde2e6dc8.gltf
index: models/oregon/wasco/index.yaml
anchor:
  lon: -121.1936293
  lat: 45.59645342
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000007345ce67654c5ec09d7c1fb358cc4640eb950dc6634c5ec0159f4ced56cc464068ffa8f2624c5ec00861246a58cc4640f0ae6994644c5ec0903ef72f5acc46407345ce67654c5ec09d7c1fb358cc4640
  bbox:
  - -121.1936893
  - 45.5964028
  - -121.1935393
  - 45.5965023
  index_anchor_offset_m: 1.17
---

# 80003388 — Moody, Malcolm A., House

300 W. 13th St., The Dalles, Wasco County, Oregon.

Status **finished**. GERS `b2c8f278-8d02-495b-ba75-c6dcde2e6dc8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003388.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003388 — Moody, Malcolm A., House (The Dalles)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1st gable plank-construction house, north front 4 bays, 6/6 sash, pent-roof door shelter, shingled-hood bay window, sandstone east end chimney, later additions; photo north front

Model: bespoke `pipeline/manual/80003388.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 63 m2, GERS `b2c8f278-8d02-495b-ba75-c6dcde2e6dc8`).
Eave 3.4 m, total 5.8 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: camera showed gable end, north 4-bay front edge-on; camera swung to front 3/4. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/80003388.py`; packet `models/oregon/by-gers/b2c8f278-8d02-495b-ba75-c6dcde2e6dc8/model.gltf` +
`metadata.json` (34716 bytes, sha256 e50844c37e37…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: sandstone east-end chimney was a small central stack and bay/pent-roof door missing; end stone chimney, hooded bay and pent porch added.

Regenerated from bespoke `pipeline/manual/80003388.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
