---
nrhp_ref: '79002130'
nrhp_refs_all:
- '79002130'
name: Cotillion Hall
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 406 SW 14th Ave.
gers_id: d1005e1e-9fc6-4661-813a-8a7cf7e4578d
status: finished
publishable: true
held_reason: null
lon: -122.68479416666668
lat: 45.52269985
eave_height_m: 13.8
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002130.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002130.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002130
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: **publishable | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/79002130.py
model_file: models/oregon/multnomah/models-by-gers/d1005e1e-9fc6-4661-813a-8a7cf7e4578d.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68479416666668
  lat: 45.52269985
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000c5a1c8a4d0ab5ec0bb6d9516e4c24640d2f99573ceab5ec0408fac57ecc2464050c8cedbd8ab5ec03a0087f5ebc246400816d1c0d9ab5ec02acf17d6e8c246401161b2a7d3ab5ec037e565a8e5c24640c5a1c8a4d0ab5ec0bb6d9516e4c24640
  bbox:
  - -122.6851656
  - 45.5225857
  - -122.6844758
  - 45.5228376
  index_anchor_offset_m: 2.78
---

# 79002130 — Cotillion Hall

406 SW 14th Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `d1005e1e-9fc6-4661-813a-8a7cf7e4578d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002130.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002130 Cotillion Hall, Portland — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/79002130-Text.pdf`, `79002130-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1914 Cotillion Hall 3st+balcony trapezoidal dark-red brick Renaissance, N Burnside 9 bays pilasters round-arch 3rd windows, end pavilions paneled parapets, sloped parapet eyebrow dormers standing-seam, belt course, W entry vaulted canopy; photos N/W elevations arches/pavilion/canopy

Model: bespoke script `pipeline/manual/79002130.py`, rooted in Overture footprint
d1005e1e-9fc6-4661-813a-8a7cf7e4578d (952 m2, Overture height 15.4 m, 3 floors,
match score 55.0). Eave 13.8 m, total 15.2 m, roof
flat, front azimuth 0 deg. Features coded explicitly in the
script from the evidence above (porch/columns/bays/dormers/chimneys/bands/
parapet/crest/awning/balconies as documented). No generic generator, no photo
textures; inference labelled in gaps.

Iterations: render1 (render1) compared with nomination photos.
Largest discrepancy: front-edge selection chose the longest edge within 60 deg
of the front azimuth, putting porch/bay/crest features on a side elevation for
short-front houses, and a few height/azimuth calls (Holmes piazza front,
Honeyman warehouse height, Jantzen sawtooth tone, Imperial Garage azimuth).
Fix applied before render2: front edge = closest-azimuth edge (tie: longest),
plus those per-building corrections. Render2 (render2) re-checked
against photos; remaining differences are footprint mismatch (if held above),
fine ornament simplification, and unseen-elevation inference.

Gaps: Unseen elevations inferred from footprint bay rhythm; undocumented inference; Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour

Files: packet `models/oregon/by-gers/d1005e1e-9fc6-4661-813a-8a7cf7e4578d/` (model.gltf, 520230 bytes,
sha256 497989d2ef30e391..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/79002130.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/79002130-Text.pdf`), nomination photos viewed (`79002130-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: end pavilions, eyebrow dormers and W entry canopy missing; added pavilion parapets, dormer row and vaulted-entry canopy block; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
