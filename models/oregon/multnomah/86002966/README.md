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
lon: -122.6909907
lat: 45.5240254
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
