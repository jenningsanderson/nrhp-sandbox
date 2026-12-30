---
nrhp_ref: '96001072'
nrhp_refs_all:
- '96001072'
name: Tunturi, Fred, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5115 N.E. Garfield
gers_id: bc51a385-1cec-4269-828e-63bdff0401ba
status: finished
publishable: true
held_reason: null
lon: -122.66293988
lat: 45.56007146
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96001072.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96001072.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96001072
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/96001072.py
model_file: models/oregon/multnomah/models-by-gers/bc51a385-1cec-4269-828e-63bdff0401ba.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66293988
  lat: 45.56007146
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000004cb093556caa5ec04d840d4fafc7464057d17a536caa5ec0fe220d13b2c74640d3591c846faa5ec0e6e03e17b2c74640c73835866faa5ec035423f53afc746404cb093556caa5ec04d840d4fafc74640
  bbox:
  - -122.6630569
  - 45.5600375
  - -122.6628617
  - 45.5601224
  index_anchor_offset_m: 1.78
---

# 96001072 — Tunturi, Fred, House

5115 N.E. Garfield, Portland, Multnomah County, Oregon.

Status **finished**. GERS `bc51a385-1cec-4269-828e-63bdff0401ba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96001072.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96001072 — Tunturi, Fred, House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1st Craftsman bungalow 1031sqft, wide overhanging roof, deep full porch brick piers, lap siding, brick chimney; nomination photos are largely family/porch views, form from Sec7

Model: bespoke `pipeline/manual/96001072.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 142 m2, GERS `bc51a385-1cec-4269-828e-63bdff0401ba`).
Eave 3.6 m, total 6.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
deep porch absent; full porch, chimney and dormer added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/96001072.py`; packet `models/oregon/by-gers/bc51a385-1cec-4269-828e-63bdff0401ba/model.gltf` +
`metadata.json` (65500 bytes, sha256 5f203952c241…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/96001072-Text.pdf`), nomination photos viewed (`96001072-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: deep full porch raised/widened with brick piers implied, eyebrow dormers enlarged/flattened. Regenerated bespoke script (no procedural generator), render3 saved: render3.
