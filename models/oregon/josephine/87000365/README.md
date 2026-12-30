---
nrhp_ref: '87000365'
nrhp_refs_all:
- '87000365'
name: Lundburg, George H., House
state: oregon
county: Josephine
county_slug: josephine
city: Grants Pass
address: 404 N.W. A St.
gers_id: af0375c3-611a-44a6-afa1-e1a74f6dc698
status: finished
publishable: true
held_reason: null
lon: -123.32830925454546
lat: 42.44512149090909
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000365.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000365.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000365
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
source_script: pipeline/manual/87000365.py
model_file: models/oregon/josephine/models-by-gers/af0375c3-611a-44a6-afa1-e1a74f6dc698.gltf
index: models/oregon/josephine/index.yaml
anchor:
  lon: -123.32830925454546
  lat: 42.44512149090909
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000c83956ce03d55ec096f9580bfd384540695c93c904d55ec0ce7ae706f9384540a504b3f803d55ec07bf25597f838454087eb072b04d55ec00a99d0c9f73845408d80650003d55ec093686e2af738454070f48cd802d55ec0c9d754ccf73845401d9da9c601d55ec09fa05e3af738454088e06eff00d55ec0bb09be69fa384540cf2d742502d55ec0df3bc505fb384540350d8ae601d55ec05bfb4c07fc384540c83956ce03d55ec096f9580bfd384540
  bbox:
  - -123.3284172
  - 42.4450429
  - -123.3281859
  - 42.4452223
  index_anchor_offset_m: 0.63
---

# 87000365 — Lundburg, George H., House

404 N.W. A St., Grants Pass, Josephine County, Oregon.

Status **finished**. GERS `af0375c3-611a-44a6-afa1-e1a74f6dc698`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000365.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: publishable independentReviewNote: separate same-agent review pass; depth limit prevented child reviewer

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000365 — Lundburg, George H., House, Grants Pass**

Verdict: publishable
Source: Nomination text read + photos viewed (cache-first; embedded photos where Photos PDF blank)
Evidence: Nomination+photos Craftsman 2.5st siding hip bracket eaves central dormer porch triple columns deck polygonal bay chimneys
Model: eave 6.6m total 9.4m roof hip, rooted in Overture footprint/GERS af0375c3-611a-44a6-afa1-e1a74f6dc698, features porch3col,dorm1,bay,chim2.
Iterations: render1 viewed vs photo/text; render2 fixes (flat-roof fan, dormers outward, bay scale, tower placement, spacing/mansard height where applicable); render3 separate independent-review pass (same agent — depth-2 cannot spawn reviewer children) rechecked evidence/footprint, single-wound flat fan + parapet, Meier setback slab; no further demotion beyond held flags above.
Gaps: unseen elevations inferred plain; secondary bay rhythm inferred; colours inferred where substitute/B&W.
Files: pipeline/manual/87000365.py; models/oregon/by-gers/af0375c3-611a-44a6-afa1-e1a74f6dc698/model.gltf + metadata.json; renders render1, render2, render3
