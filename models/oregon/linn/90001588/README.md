---
nrhp_ref: '90001588'
nrhp_refs_all:
- '90001588'
name: Crandall, Louis A., House
state: oregon
county: Linn
county_slug: linn
city: Lebanon
address: 959 Main St.
gers_id: db74e230-9ae0-4dd4-9edb-57ebf7044112
status: finished
publishable: true
held_reason: null
lon: -122.90678319999999
lat: 44.5368222
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001588.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001588.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001588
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
source_script: pipeline/manual/90001588.py
model_file: models/oregon/linn/models-by-gers/db74e230-9ae0-4dd4-9edb-57ebf7044112.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -122.90678319999999
  lat: 44.5368222
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000061c1fd8007ba5ec0dffdf15eb5444640323d618907ba5ec030f0dc7bb8444640e33785950aba5ec090f8156bb844464012bc218d0aba5ec03e062b4eb544464061c1fd8007ba5ec0dffdf15eb5444640
  bbox:
  - -122.906896
  - 44.536783
  - -122.906708
  - 44.53688
  index_anchor_offset_m: 1.81
---

# 90001588 — Crandall, Louis A., House

959 Main St., Lebanon, Linn County, Oregon.

Status **finished**. GERS `db74e230-9ae0-4dd4-9edb-57ebf7044112`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001588.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001588 Crandall, Louis A., House, Lebanon — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/90001588-Text.pdf`, `90001588-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 2.5st Foursquare/Craftsman weatherboard 1st + cedar shingle 2nd beltcourse, low hip + hipped dormers N/W/S wide flaring eaves exposed rafters, full-length W front porch hipped Ionic columns, chimney; photos front porch/dormers, shingled upper

Model: bespoke script `pipeline/manual/90001588.py`, rooted in Overture footprint
db74e230-9ae0-4dd4-9edb-57ebf7044112 (156 m2, Overture height 4.427616119384766 m, None floors,
match score 55.0). Eave 6.4 m, total 9.2 m, roof
hip, front azimuth 270 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/db74e230-9ae0-4dd4-9edb-57ebf7044112/` (model.gltf, 94236 bytes,
sha256 3f8f92b2f55bbaa6..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/90001588.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/90001588-Text.pdf`), nomination photos viewed (`90001588-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: full W porch, hipped dormers and shingled upper story missing in render2; added porch/columns, three dormers and dark upper band; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
