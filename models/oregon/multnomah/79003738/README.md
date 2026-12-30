---
nrhp_ref: '79003738'
nrhp_refs_all:
- '79003738'
name: Ambassador Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1209 SW 6th Ave.
gers_id: 74d9fc80-1d52-4b6a-a6ca-c9e23857c697
status: finished
publishable: true
held_reason: null
lon: -122.68080590222222
lat: 45.51566476666667
eave_height_m: 27.9
total_height_m: 29.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79003738.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79003738.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79003738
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
source_script: pipeline/manual/79003738.py
model_file: models/oregon/multnomah/models-by-gers/74d9fc80-1d52-4b6a-a6ca-c9e23857c697.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68080590222222
  lat: 45.51566476666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000002d000000f56970b694ab5ec06eff250406c246405bd3bce394ab5ec0a45a9fcd05c2464001fe840e95ab5ec0568f45e405c246406c521be695ab5ec0c3dbdec902c246407f81c58693ab5ec0edbce88601c24640fc71fbe593ab5ec0be6c962600c24640e942514596ab5ec0948b8c6901c24640ad2704bc96ab5ec018e6a9b3ffc14640adb13a2897ab5ec05aad5d24fec14640b56cad2f92ab5ec02cbf677ffbc14640f7e80df791ab5ec05081ddfafac14640df05007d91ab5ec08ce145bafac14640743ba01191ab5ec0a37f38fefac14640c853a06090ab5ec0c66350b7fdc1464098fd158d90ab5ec0368fc360fec146402d301ae890ab5ec0eff66a91fec14640560bec3191ab5ec0bf16aa51fec1464062cd12ae91ab5ec0ad35ef93fec14640a32fce2992ab5ec007955dd5fec14640a346d73b92ab5ec0f4e1b43bffc14640e59189a592ab5ec054461273ffc1464056a98f7692ab5ec041ef8d2100c24640fd602a4792ab5ec09ad832cf00c24640213aa9d491ab5ec02937f69100c246401bc28c8491ab5ec05f1ca6c700c24640681ab91391ab5ec018fa168c00c24640b672e5a290ab5ec03b18b14f00c24640b056ed9a90ab5ec05f0839efffc1464010d5ef1d90ab5ec071e9f3acffc14640b65e78ca8fab5ec0e8610dbcffc146405226dafa8eab5ec0e1229cbb02c24640ab5736188fab5ec093b3661a03c24640c2233b808fab5ec05e58ed5003c24640c27f5fc88fab5ec0bd32141c03c2464003835ac290ab5ec02e3075a103c246402d1911d690ab5ec0ab09a2ee03c246409ed1562591ab5ec0bc74931804c246404513286291ab5ec093c7d3f203c24640fc2f7ce992ab5ec0c25fddc204c24640d3c7d7f992ab5ec0e635c01605c24640201d684f93ab5ec0e05ee34405c246405b1e108d93ab5ec07af5961705c2464090bb085394ab5ec02781728005c246400734226294ab5ec00996d9d605c24640f56970b694ab5ec06eff250406c24640
  bbox:
  - -122.6811009
  - 45.5154641
  - -122.6806018
  - 45.5158086
  index_anchor_offset_m: 15.31
---

# 79003738 — Ambassador Apartments

1209 SW 6th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `74d9fc80-1d52-4b6a-a6ca-c9e23857c697`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79003738.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79003738 — Ambassador Apartments (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 9st H-plan Columbian brick/Boise sandstone Period/Jacobethan, east recess entry bay projections ground-to-roof crenelated parapet balustrade, north/south bays from 3rd belt course, quoining escutcheons broken-pediment 3rd unit; photos east recess entry + east facade

Model: bespoke `pipeline/manual/79003738.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 748 m2, GERS `74d9fc80-1d52-4b6a-a6ca-c9e23857c697`).
Eave 27.9 m, total 29.5 m, roof `flat`.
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


Files: script `pipeline/manual/79003738.py`; packet `models/oregon/by-gers/74d9fc80-1d52-4b6a-a6ca-c9e23857c697/model.gltf` +
`metadata.json` (922188 bytes, sha256 3553b4b2f8e3b46a…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).

Regenerated from bespoke `pipeline/manual/79003738.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
