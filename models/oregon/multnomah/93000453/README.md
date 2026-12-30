---
nrhp_ref: '93000453'
nrhp_refs_all:
- '93000453'
name: Digman--Zidell House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2959 SW. Bennington Dr.
gers_id: f55f9379-f322-43ca-a238-1fe433685af0
status: finished
publishable: true
held_reason: null
lon: -122.71192343157894
lat: 45.52066133157895
eave_height_m: 6.4
total_height_m: 7.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000453.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000453.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000453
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
source_script: pipeline/manual/93000453.py
model_file: models/oregon/multnomah/models-by-gers/f55f9379-f322-43ca-a238-1fe433685af0.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.71192343157894
  lat: 45.52066133157895
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000013000000051901158ead5ec034ebd67ca6c246402dee9aeb8fad5ec0d40a783ea8c2464016c3d50190ad5ec0c29f8614a8c2464039549d1f90ad5ec0da0f6734a8c24640e69a5d5290ad5ec01542bdcfa7c24640c209963490ad5ec0ce4d40b8a7c24640f1a19f0491ad5ec0e162450da6c2464027874f3a91ad5ec040c7a244a6c24640f7a3f2c091ad5ec029154328a5c24640d3122ba391ad5ec0e120c610a5c24640d354aa9f92ad5ec0c427f801a3c24640f8054f7c90ad5ec0e9efa5f0a0c24640a4d9e15490ad5ec0dd41ec4ca1c246404b7a731390ad5ec0ae612b0da1c24640c8282a768fad5ec0d77e7c53a2c24640104bb9b18fad5ec036e3d98aa2c2464040bbe8d08ead5ec09441ff4ea4c2464087dd770c8fad5ec0f3a55c86a4c24640051901158ead5ec034ebd67ca6c24640
  bbox:
  - -122.7120742
  - 45.5205365
  - -122.711797
  - 45.5207594
  index_anchor_offset_m: 1.2
---

# 93000453 — Digman--Zidell House

2959 SW. Bennington Dr., Portland, Multnomah County, Oregon.

Status **finished**. GERS `f55f9379-f322-43ca-a238-1fe433685af0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000453.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000453 — Digman--Zidell House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/93000453-Text.pdf`, `93000453-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1930 Spanish Colonial Revival white cement plaster, flat roof behind red Spanish tile fringe, round-headed living window + iron balcony, principal rooms upper/lower level; photo white stucco arches tile eave

Model: bespoke `pipeline/manual/93000453.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 270 m2, GERS `f55f9379-f322-43ca-a238-1fe433685af0`).
Eave 6.4 m, total 7.3 m, roof `flat`, floors/opening rows 2.
Features written in script: tile, balcony, arch.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was front-edge/render-azimuth choice hiding the principal facade features
(and, where applicable, roof/feature placement noted in script comments).
Render2 after fix: render azimuth corrected to principal front elevation,
feature placement corrected where render1 put it on a long side.
Renders: render1, render2.

Gaps: Secondary elevations/additions simplified to footprint walls + principal
roof mass; fine ornament (brackets, cresting, patterned shingles/brick,
signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/93000453.py`; packet `models/oregon/by-gers/f55f9379-f322-43ca-a238-1fe433685af0/model.gltf` +
`metadata.json` (131242 bytes, sha256 e4aabced2a8d…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/93000453-Text.pdf`), nomination photos viewed (`93000453-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: render2 showed plain rear slab; round-headed living window/iron balcony and tile fringe were on far side, azimuth corrected to principal front and arch window enlarged, balconies reduced to the single ornamental balcony. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
