---
nrhp_ref: '87000677'
nrhp_refs_all:
- '87000677'
name: Honeyman, David T. and Nan Wood, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1728 S.W. Prospect Dr.
gers_id: c8db64bb-63ea-43af-9bef-9f410bb06d93
status: finished
publishable: true
held_reason: null
lon: -122.69782158461538
lat: 45.51727366153846
eave_height_m: 7.6
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000677.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000677.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000677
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
source_script: pipeline/manual/87000677.py
model_file: models/oregon/multnomah/models-by-gers/c8db64bb-63ea-43af-9bef-9f410bb06d93.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69782158461538
  lat: 45.51727366153846
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d0000008065a549a9ac5ec06f1dd25e33c2464098c11891a8ac5ec0a45ea6dc33c24640bc3bd79ca8ac5ec00924175234c24640f3a2c04ca5ac5ec049f3c7b436c24640b1db0cdca6ac5ec09464c2d43bc24640082f0b37aaac5ec0b32781cd39c246408bf9b9a1a9ac5ec09057d6ec37c246400e4b033faaac5ec0d8c11c9837c24640d93741e5a9ac5ec02c50e67a36c24640e4b1b0f1aaac5ec0ead621ed35c24640b530b033aaac5ec0a4d46f7033c24640745bc75da9ac5ec080b6d5ac33c246408065a549a9ac5ec06f1dd25e33c24640
  bbox:
  - -122.6979336
  - 45.5171927
  - -122.6975891
  - 45.5174509
  index_anchor_offset_m: 8.62
---

# 87000677 — Honeyman, David T. and Nan Wood, House

1728 S.W. Prospect Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `c8db64bb-63ea-43af-9bef-9f410bb06d93`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000677.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000677 — Honeyman, David T. and Nan Wood, House, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination: 2st+attic Colonial Revival weatherboards low truncated hip full-length 2st portico 6 Composite columns entablature attic balustrade tripartite French doors 12/12 sash photo east
Model: eave 7.6m total 9.2m roof hip, rooted in Overture footprint/GERS c8db64bb-63ea-43af-9bef-9f410bb06d93, features portico6,balustrade.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/87000677.py; models/oregon/by-gers/c8db64bb-63ea-43af-9bef-9f410bb06d93/model.gltf + metadata.json; renders render1, render2, render3
