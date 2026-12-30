---
nrhp_ref: '95000689'
nrhp_refs_all:
- '95000689'
name: Elkins Flour Mill
state: oregon
county: Linn
county_slug: linn
city: Lebanon
address: Bounded by US 20, Industrial Way, the Santiam--Albany Canal and the Callaghan RR tracks
gers_id: 368bd07b-a5f6-4dd8-9707-80d9cf2ef72b
status: finished
publishable: true
held_reason: null
lon: -122.9064018
lat: 44.5475322
eave_height_m: 8.6
total_height_m: 12.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/95000689.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/95000689.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/95000689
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
source_script: pipeline/manual/95000689.py
model_file: models/oregon/linn/models-by-gers/368bd07b-a5f6-4dd8-9707-80d9cf2ef72b.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -122.9064018
  lat: 44.5475322
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000170e846401ba5ec037177fdb13464640e789e76c01ba5ec0357ba015184646408df0f62004ba5ec065ff3c0d18464640bc74931804ba5ec0679b1bd313464640170e846401ba5ec037177fdb13464640
  bbox:
  - -122.906502
  - 44.54748
  - -122.906335
  - 44.54761
  index_anchor_offset_m: 1.94
---

# 95000689 — Elkins Flour Mill

Bounded by US 20, Industrial Way, the Santiam--Albany Canal and the Callaghan RR tracks, Lebanon, Linn County, Oregon.

Status **finished**. GERS `368bd07b-a5f6-4dd8-9707-80d9cf2ef72b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/95000689.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**95000689 Elkins Flour Mill, Lebanon — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/95000689-Text.pdf`, `95000689-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Elkins flour mill 3st post&girt weatherboard 36x40ft, steep 40-45deg gable wood shingle ridge N-S wide overhang exposed rafters, 6/6 sash, N symmetrical entry facade, vertical shiplap skirt below water table; photos to verify

Model: bespoke script `pipeline/manual/95000689.py`, rooted in Overture footprint
368bd07b-a5f6-4dd8-9707-80d9cf2ef72b (188 m2, Overture height 7.41949462890625 m, None floors,
match score 55.0). Eave 8.6 m, total 12.2 m, roof
gable, front azimuth 0 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/368bd07b-a5f6-4dd8-9707-80d9cf2ef72b/` (model.gltf, 121766 bytes,
sha256 302a884e20d13b8d..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/95000689.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/95000689-Text.pdf`), nomination photos viewed (`95000689-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: hip/pyramid roof misstated steep N-S gable; true gable overlay, sparse north entry facade and shiplap skirt emphasized; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
