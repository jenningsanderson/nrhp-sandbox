---
nrhp_ref: '92001308'
nrhp_refs_all:
- '92001308'
name: Breuer Building
state: oregon
county: Coos
county_slug: coos
city: Bandon
address: 460 W. First Ave.
gers_id: 14266e9e-67b1-4b38-89c5-e21c625b7045
status: finished
publishable: true
held_reason: null
lon: -124.41833030000001
lat: 43.12076896
eave_height_m: 6.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92001308.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92001308.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92001308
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
source_script: pipeline/manual/92001308.py
model_file: models/oregon/coos/models-by-gers/14266e9e-67b1-4b38-89c5-e21c625b7045.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.41833030000001
  lat: 43.12076896
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a000000c40b7d0bc61a5fc00ab0d9db778f45401e3dd928c61a5fc040811c39778f45403b3cdfaac61a5fc04ce71e6d778f4540f932ac3dc71a5fc0bf38a748748f4540f47574b7c61a5fc01e13ce13748f4540ee9e97e5c61a5fc0f551a115738f4540d7aab8ccc41a5fc0077b1343728f45401e7123c0c41a5fc0a8a0ec77728f4540dd9b3aeac31a5fc0f3599e07778f4540c40b7d0bc61a5fc00ab0d9db778f4540
  bbox:
  - -124.4184107
  - 43.1206745
  - -124.4182077
  - 43.1208453
  index_anchor_offset_m: 1.99
---

# 92001308 — Breuer Building

460 W. First Ave., Bandon, Coos County, Oregon.

Status **finished**. GERS `14266e9e-67b1-4b38-89c5-e21c625b7045`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92001308.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92001308 Breuer Building, Bandon — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/92001308-Text.pdf`, `92001308-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1905 2st balloon-frame coved siding main 25x48ft shingled hip roof + 1st shed-roof cobbler annex W 16x40ft false front, 2nd-floor balconies S+N, centered S storefront entry; historic photos hip main block, annex, boardwalk

Model: bespoke script `pipeline/manual/92001308.py`, rooted in Overture footprint
14266e9e-67b1-4b38-89c5-e21c625b7045 (211 m2, Overture height 6.5103044509887695 m, None floors,
match score 55.0). Eave 6.4 m, total 8.6 m, roof
hip, front azimuth 180 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/14266e9e-67b1-4b38-89c5-e21c625b7045/` (model.gltf, 110329 bytes,
sha256 58761f3a076c6dd2..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/92001308.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/92001308-Text.pdf`), nomination photos viewed (`92001308-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: second-floor balcony and 1-story false-front annex missing; added balcony slab/rail/posts and annex parapet/storefront; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
