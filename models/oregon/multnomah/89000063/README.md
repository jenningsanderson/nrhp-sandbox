---
nrhp_ref: '89000063'
nrhp_refs_all:
- '89000063'
name: Gilliland, Lewis T., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2229 NE Brazee
gers_id: d14dcd45-7f13-4842-b044-9827c628e40c
status: finished
publishable: true
held_reason: null
lon: -122.6425306
lat: 45.5407517
eave_height_m: 5.0
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000063.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000063.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000063
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000063.py
model_file: models/oregon/multnomah/models-by-gers/d14dcd45-7f13-4842-b044-9827c628e40c.gltf
index: models/oregon/multnomah/index.yaml
---

# 89000063 — Gilliland, Lewis T., House

2229 NE Brazee, Portland, Multnomah County, Oregon.

Status **finished**. GERS `d14dcd45-7f13-4842-b044-9827c628e40c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000063.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000063 — Gilliland, Lewis T., House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1910 Gilliland Craftsman 1.5st U-plan shingle-clad, rock-faced sandstone pergola entrance court S flanked projecting gable ends, E large porch, rear kitchen addition N, multi-pane windows stone fireplace chimney; photo twin gables pergola court

Model: bespoke `pipeline/manual/89000063.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 280 m2, GERS `d14dcd45-7f13-4842-b044-9827c628e40c`).
Eave 5.0 m, total 8.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
stone fireplace chimney; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/89000063.py`; packet `models/oregon/by-gers/d14dcd45-7f13-4842-b044-9827c628e40c/model.gltf` +
`metadata.json` (145159 bytes, sha256 d800c185455e…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/89000063-Text.pdf), nomination photos viewed (conflation/oregon/cache/89000063-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: wall lightened to white shingle photo, south pergola court added, stone chimney enlarged. Regenerated bespoke script (no procedural generator), render3 saved: render3.
