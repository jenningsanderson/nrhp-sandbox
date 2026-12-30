---
nrhp_ref: '86002966'
nrhp_refs_all:
- '86002966'
name: Belle Court Apartments
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 120 N.W. Trinity Pl.
gers_id: 8e270057-60c4-4e59-bd92-e910a413bc1a
status: finished
publishable: true
held_reason: null
lon: -122.69097536956522
lat: 45.523994843478256
eave_height_m: 14.4
total_height_m: 14.950000000000001
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86002966.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86002966.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86002966
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReviewNote: separate same-agent review pass; depth limit prevented child
    reviewer'
sculpt: sculpt.py
source_script: pipeline/manual/86002966.py
model_file: models/oregon/multnomah/models-by-gers/8e270057-60c4-4e59-bd92-e910a413bc1a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69097536956522
  lat: 45.523994843478256
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000017000000ac5ed9603cac5ec0831e204e16c3464058326c393cac5ec0466117450fc3464041f339773bac5ec016dd7a4d0fc3464005f291393bac5ec093d04ce60ec346409bf91faa3aac5ec05814c0de0ec346402f74db743aac5ec016dd7a4d0fc34640eeb25f773aac5ec056ac2bb011c34640540e773f38ac5ec09268b8b711c34640e9b6442e38ac5ec0bd0743780fc3464007d0effb37ac5ec0ab402d060fc34640ba1e3b5e37ac5ec0ab402d060fc346401f155a3137ac5ec0814bb6700fc3464055736f3436ac5ec0c83f33880fc34640b5a9ba4736ac5ec00ecc1b7112c3464079a8120a36ac5ec0f7894d7512c346401aa0d91a36ac5ec07f390e1714c346409762fd5536ac5ec0967bdc1214c34640afbbd46336ac5ec01e3f0a8d16c3464042d1973938ac5ec0ef8c5b7116c3464042d1973938ac5ec04edd4bd015c346401daa29c93aac5ec0e36e10ad15c3464065879dce3aac5ec0a798de5916c34640ac5ed9603cac5ec0831e204e16c34640
  bbox:
  - -122.6911852
  - 45.5238913
  - -122.6907983
  - 45.5241257
  index_anchor_offset_m: 3.58
---

# 86002966 — Belle Court Apartments

120 N.W. Trinity Pl., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8e270057-60c4-4e59-bd92-e910a413bc1a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86002966.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Oriel polygonal plan simplified to rectangular projecting bays with stone caps; brick bond patterns not modelled
- Render1->2 iteration recorded in REVIEW.md

## Judge / review summary

independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86002966 Belle Court Apartments — REVIEW**

Status: **publishable**

Evidence: 1912 Jacobethan 4st U-plan court, red brick cast stone, oriels, castellated parapet.

Iteration (render1 -> render2, vs photos/text): Render1 fan roof filled court + wrong edge indices banded windows; segmented roof, remapped edges. Render2 U court + oriels match south photo.

Gaps: Oriel facets simplified.

Script: `pipeline/manual/86002966.py` · Renders: render1, render2

Independent-review pass: re-read evidence, re-viewed render2/photo evidence, checked footprint-vs-text, produced render3; largest discrepancies fixed where noted in script/metadata. Note: depth-2 subagent could not spawn separate reviewer children, so this was a separate self-review pass, not a different agent. Status after review: **publishable**.
