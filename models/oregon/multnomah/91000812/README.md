---
nrhp_ref: '91000812'
nrhp_refs_all:
- '91000812'
name: Jantzen Knitting Mills Company Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1935 NE. Glisan St.
gers_id: 4159d7f8-6a92-4ddb-8713-1f5d11aa864c
status: finished
publishable: true
held_reason: null
lon: -122.64591049999999
lat: 45.52720866
eave_height_m: 8.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000812.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000812.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000812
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
source_script: pipeline/manual/91000812.py
model_file: models/oregon/multnomah/models-by-gers/4159d7f8-6a92-4ddb-8713-1f5d11aa864c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64591049999999
  lat: 45.52720866
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000caba247351a95ec085f6a05687c346409a95ed435ea95ec0a9705f6287c34640b2eec4515ea95ec0f9a303ed69c34640e213fc8051a95ec0d62945e169c34640caba247351a95ec085f6a05687c34640
  bbox:
  - -122.6463818
  - 45.5266687
  - -122.6455963
  - 45.5275691
  index_anchor_offset_m: 11.66
---

# 91000812 — Jantzen Knitting Mills Company Building

1935 NE. Glisan St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `4159d7f8-6a92-4ddb-8713-1f5d11aa864c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000812.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000812 Jantzen Knitting Mills Company Building, Portland — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/91000812-Text.pdf`, `91000812-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Jantzen Art Deco 2st RC textured stucco stages 1929 100x180ft +1937 copy +1945, pilasters 20ft steel sash spandrel, zigzag cornice parapet fan/shell panels, Diving Girl medallions corners, sawtooth clerestory roof concealed by parapet, entrance canopies; photos to verify

Model: bespoke script `pipeline/manual/91000812.py`, rooted in Overture footprint
4159d7f8-6a92-4ddb-8713-1f5d11aa864c (6101 m2, Overture height 9.092231750488281 m, None floors,
match score 55.0). Eave 8.6 m, total 9.4 m, roof
none, front azimuth 180 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/4159d7f8-6a92-4ddb-8713-1f5d11aa864c/` (model.gltf, 266710 bytes,
sha256 5735a5fcaa3345b3..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/91000812.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/91000812-Text.pdf`), nomination photos viewed (`91000812-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: sawtooth roof exposed as dark slabs contrary to parapet-concealed clerestory; raised parapet band, corner medallions and entrance canopies added; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
