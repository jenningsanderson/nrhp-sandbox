---
nrhp_ref: '77001098'
nrhp_refs_all:
- '77001098'
name: Barlow, William, House
state: oregon
county: Clackamas
county_slug: clackamas
city: Canby
address: SW of Canby, 24670 U.S. 99E
gers_id: 6b7bd257-2adf-4a2a-9066-0e6ff809e5f3
status: finished
publishable: true
held_reason: null
lon: -122.71758115
lat: 45.25240074166666
eave_height_m: 6.6
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001098.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001098.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001098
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
source_script: pipeline/manual/77001098.py
model_file: models/oregon/clackamas/models-by-gers/6b7bd257-2adf-4a2a-9066-0e6ff809e5f3.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.71758115
  lat: 45.25240074166666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000c000000a56b26dfecad5ec0256b1ed14ea0464081673167ecad5ec0d7e143e44fa0464046387705ecad5ec012b23dc450a04640997bed3eecad5ec0f49892f650a04640f8b13852ecad5ec0b9aef3ca50a04640cea21c71edad5ec065f217c451a046408b659f6cefad5ec002f797384da0464033993b44edad5ec0df26ed574ba04640220038f6ecad5ec0df0c480c4ca0464034cae9a1ecad5ec0b63176c24ba046401c5da5bbebad5ec0fca9f1d24da04640a56b26dfecad5ec0256b1ed14ea04640
  bbox:
  - -122.7177383
  - 45.2522993
  - -122.717513
  - 45.2524953
  index_anchor_offset_m: 3.89
---

# 77001098 — Barlow, William, House

SW of Canby, 24670 U.S. 99E, Canby, Clackamas County, Oregon.

Status **finished**. GERS `6b7bd257-2adf-4a2a-9066-0e6ff809e5f3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001098.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**77001098 Barlow, William, House, Canby — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/77001098-Text.pdf`, `77001098-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1885 High Victorian Italianate 2st clapboard main 35x45ft + 2st ell 20x25ft SE rear, truncated hip roofs, two slant-sided bays flanking entry, bracketed cornice/paneled frieze, segmental windows, added W+N porch with segmental arches; photos front(W) looking NE arched porch/bays, rear ell

Model: bespoke script `pipeline/manual/77001098.py`, rooted in Overture footprint
6b7bd257-2adf-4a2a-9066-0e6ff809e5f3 (203 m2, Overture height 7.6 m, None floors,
match score 55.0). Eave 6.6 m, total 9.0 m, roof
hip, front azimuth 250 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/6b7bd257-2adf-4a2a-9066-0e6ff809e5f3/` (model.gltf, 215796 bytes,
sha256 3e334e9eeb204a48..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/77001098.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/77001098-Text.pdf`), nomination photos viewed (`77001098-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: render2 showed rear long elevation, slant bays/entry porch hidden; render3 front azimuth, enlarged flanking bays and bracketed porch, truncated-hip cap; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
