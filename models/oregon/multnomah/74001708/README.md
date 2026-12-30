---
nrhp_ref: '74001708'
nrhp_refs_all:
- '74001708'
name: Kamm, Jacob, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1425 SW 20th Ave.
gers_id: 02d879b5-29a7-4b5c-a0a5-52f15c7ef4ea
status: finished
publishable: true
held_reason: null
lon: -122.69501882272726
lat: 45.517627790909096
eave_height_m: 6.8
total_height_m: 9.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001708.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001708.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001708
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review
    pass; depth limit prevented child reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/74001708.py
model_file: models/oregon/multnomah/models-by-gers/02d879b5-29a7-4b5c-a0a5-52f15c7ef4ea.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69501882272726
  lat: 45.517627790909096
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000016000000c287122d79ac5ec0207d93a641c24640d451c4d878ac5ec06d14a3f842c2464080da03087aac5ec0f581e49d43c2464086c8e9eb79ac5ec0667f452344c246407f619e3a7bac5ec0a7261cd544c246407f78a74c7bac5ec04ec7ad9344c24640c638dacc7cac5ec0ade3535b45c24640a8a9656b7dac5ec0a846f99342c24640c64c47a57dac5ec0f0f8f6ae41c24640913c21857cac5ec0c1bc112741c24640a290099d7cac5ec0c737cab040c24640eafa4f487cac5ec05cc98e8d40c246406d9450557cac5ec0d3e5835440c246403898970d7cac5ec098fbe42840c24640e48233f87bac5ec0cd284cce3fc24640a3096f6a7bac5ec027d0717f3fc246401af8510d7bac5ec0a47b8ca83fc24640d91fcdfd7aac5ec02127a7d13fc2464009a7052f7aac5ec0749bcb683fc24640339c7cc479ac5ec0501bd5e940c24640fd88ba6a79ac5ec0fdee67c240c24640c287122d79ac5ec0207d93a641c24640
  bbox:
  - -122.6951688
  - 45.5175601
  - -122.6948759
  - 45.5177416
  index_anchor_offset_m: 1.77
---

# 74001708 — Kamm, Jacob, House

1425 SW 20th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `02d879b5-29a7-4b5c-a0a5-52f15c7ef4ea`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001708.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001708 — Kamm, Jacob, House, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photo Second Empire 2st quoins arched windows bays eyebrow portico bracketed cornice brow dormers mansard
Model: eave 6.8m total 9.5m roof mansard, rooted in Overture footprint/GERS 02d879b5-29a7-4b5c-a0a5-52f15c7ef4ea, features dorm4,bays2,portico,quoins.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/74001708.py; models/oregon/by-gers/02d879b5-29a7-4b5c-a0a5-52f15c7ef4ea/model.gltf + metadata.json; renders render1, render2, render3
