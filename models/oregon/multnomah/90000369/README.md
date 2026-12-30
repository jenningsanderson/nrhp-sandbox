---
nrhp_ref: '90000369'
nrhp_refs_all:
- '90000369'
name: Jacobberger, Josef, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1502 SW. Upper Hall St.
gers_id: 493454be-09a6-454f-8d91-3a715d2678b0
status: finished
publishable: true
held_reason: null
lon: -122.6920694
lat: 45.5125851
eave_height_m: 6.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000369.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000369.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000369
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
source_script: pipeline/manual/90000369.py
model_file: models/oregon/multnomah/models-by-gers/493454be-09a6-454f-8d91-3a715d2678b0.gltf
index: models/oregon/multnomah/index.yaml
---

# 90000369 — Jacobberger, Josef, House

1502 SW. Upper Hall St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `493454be-09a6-454f-8d91-3a715d2678b0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000369.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000369 — Jacobberger, Josef, House, Portland**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos Arts Crafts gray shingles steep double cross gables cantilever bay brackets recessed entry porch 2st balcony
Model: eave 6.2m total 9.8m roof gable, rooted in Overture footprint/GERS 493454be-09a6-454f-8d91-3a715d2678b0, features bay2,porch,balcony.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/90000369.py; models/oregon/by-gers/493454be-09a6-454f-8d91-3a715d2678b0/model.gltf + metadata.json; renders render1, render2, render3
