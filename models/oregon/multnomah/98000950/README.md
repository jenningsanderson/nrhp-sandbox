---
nrhp_ref: '98000950'
nrhp_refs_all:
- '98000950'
name: Hryszko Brothers Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 836 N. Russell St.
gers_id: 8a00e25f-eec0-4d0f-9330-65098eb8a672
status: finished
publishable: true
held_reason: null
lon: -122.67544872
lat: 45.54081716
eave_height_m: 7.4
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98000950.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98000950.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98000950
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
source_script: pipeline/manual/98000950.py
model_file: models/oregon/multnomah/models-by-gers/8a00e25f-eec0-4d0f-9330-65098eb8a672.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67544872
  lat: 45.54081716
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000cb9761ed39ab5ec0a53f451f3dc5464017748c753bab5ec0647ec9213dc546405330197d3bab5ec08645fb0e34c546400654eef439ab5ec0c806770c34c54640cb9761ed39ab5ec0a53f451f3dc54640
  bbox:
  - -122.6755059
  - 45.5406509
  - -122.6754106
  - 45.5409281
  index_anchor_offset_m: 3.15
---

# 98000950 — Hryszko Brothers Building

836 N. Russell St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `8a00e25f-eec0-4d0f-9330-65098eb8a672`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98000950.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**98000950 — Hryszko Brothers Building, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination Commercial brick galvanized cornice photo 2st narrow Russell storefront upper sash parapet
Model: eave 7.4m total 8.9m roof flat, rooted in Overture footprint/GERS 8a00e25f-eec0-4d0f-9330-65098eb8a672, features storefront,cornice.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/98000950.py; models/oregon/by-gers/8a00e25f-eec0-4d0f-9330-65098eb8a672/model.gltf + metadata.json; renders render1, render2, render3
