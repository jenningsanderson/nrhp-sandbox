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
lon: -122.6977405
lat: 45.5173267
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
