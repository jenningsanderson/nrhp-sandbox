---
nrhp_ref: '84000126'
nrhp_refs_all:
- '84000126'
name: Staples, Norris, House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 1031 14th St.
gers_id: e726023f-f950-45bd-a5ad-3758f901aac6
status: finished
publishable: true
held_reason: null
lon: -123.82845458888889
lat: 46.18384293333333
eave_height_m: 6.2
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000126.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000126.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000126
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/84000126.py
model_file: models/oregon/clatsop/models-by-gers/e726023f-f950-45bd-a5ad-3758f901aac6.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.82845458888889
  lat: 46.18384293333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000009850c1e105f55ec0f6d95c90881747407f958d1807f55ec013211a82881747408b9f6b0407f55ec0273c574a85174740b16d516603f55ec0f7e5cc7685174740b7a0528003f55ec0ef16ed9689174740f8448df804f55ec0ba5f4f85891747406fa69df504f55ec03120200489174740568f45e405f55ec00da661f8881747409850c1e105f55ec0f6d95c9088174740
  bbox:
  - -123.8285581
  - 46.1837552
  - -123.8283325
  - 46.1838864
  index_anchor_offset_m: 4.05
---

# 84000126 — Staples, Norris, House

1031 14th St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `e726023f-f950-45bd-a5ad-3758f901aac6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84000126.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84000126 — Staples, Norris, House (Astoria)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st Craftsman Bungalow, low flared hip roofs, narrow weatherboard, 46ft east veranda wrapping north, square columns, bay windows, brick chimney; photo east elevation

Model: bespoke `pipeline/manual/84000126.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 214 m2, GERS `e726023f-f950-45bd-a5ad-3758f901aac6`).
Eave 6.2 m, total 9.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
veranda read as shallow slab; deepened porch and added bay/chimney. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/84000126.py`; packet `models/oregon/by-gers/e726023f-f950-45bd-a5ad-3758f901aac6/model.gltf` +
`metadata.json` (119111 bytes, sha256 e5a460e13719…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/84000126-Text.pdf`), nomination photos viewed (`84000126-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: east veranda widened/deepened to Sec7 46ft wrap, dormers enlarged to gabled east dormer scale, tall brick chimney, azimuth to east front. Regenerated bespoke script (no procedural generator), render3 saved: render3.
