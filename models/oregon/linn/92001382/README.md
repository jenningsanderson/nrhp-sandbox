---
nrhp_ref: '92001382'
nrhp_refs_all:
- '92001382'
name: Harrisburg Odd Fellows Hall
state: oregon
county: Linn
county_slug: linn
city: Harrisburg
address: 190 Smith St.
gers_id: 06c2cc41-f6b8-4616-b74d-befe9bfd5f01
status: finished
publishable: true
held_reason: null
lon: -123.17107639999999
lat: 44.27212068
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001382.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001382.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001382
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
source_script: pipeline/manual/92001382.py
model_file: models/oregon/linn/models-by-gers/06c2cc41-f6b8-4616-b74d-befe9bfd5f01.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -123.17107639999999
  lat: 44.27212068
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d1da7e43f2ca5ec0d9f39084d82246409b4bbbe2f3ca5ec06eb36785d82246408f2ad4e4f3ca5ec01f076f59cf224640c6b99745f2ca5ec08a479858cf224640d1da7e43f2ca5ec0d9f39084d8224640
  bbox:
  - -123.1711361
  - 44.2719527
  - -123.1710366
  - 44.2722327
  index_anchor_offset_m: 3.19
---

# 92001382 — Harrisburg Odd Fellows Hall

190 Smith St., Harrisburg, Linn County, Oregon.

Status **finished**. GERS `06c2cc41-f6b8-4616-b74d-befe9bfd5f01`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001382.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001382 Harrisburg Odd Fellows Hall, Harrisburg — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/92001382-Text.pdf`, `92001382-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Harrisburg IOOF 2st brick Italianate 25x100ft front N Smith St, storefront recessed entry transoms cast-iron elements, segmental-arch 2nd windows corbelled heads keystones belt course, ornate cornice removed, 2st brick rear addition; photos to verify

Model: bespoke script `pipeline/manual/92001382.py`, rooted in Overture footprint
06c2cc41-f6b8-4616-b74d-befe9bfd5f01 (246 m2, Overture height None m, None floors,
match score 55.0). Eave 7.6 m, total 8.4 m, roof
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

Files: packet `models/oregon/by-gers/06c2cc41-f6b8-4616-b74d-befe9bfd5f01/` (model.gltf, 213380 bytes,
sha256 c0f389d63872ed43..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/92001382.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/92001382-Text.pdf`), nomination photos viewed (`92001382-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: non-documented awning removed; recessed storefront with transoms, segmental-arch upper windows and corbelled parapet emphasized; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
