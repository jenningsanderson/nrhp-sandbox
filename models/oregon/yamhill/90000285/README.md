---
nrhp_ref: '90000285'
nrhp_refs_all:
- '90000285'
name: Cate, Asa F., Farm Ensemble
state: oregon
county: Yamhill
county_slug: yamhill
city: McMinnville
address: 16900 NW. Baker Creek Rd.
gers_id: 63179617-e6dc-4a07-b1a3-dc61d31543ed
status: finished
publishable: true
held_reason: null
lon: -123.2889006111111
lat: 45.230988644444444
eave_height_m: 5.8
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000285.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000285.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000285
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
source_script: pipeline/manual/90000285.py
model_file: models/oregon/yamhill/models-by-gers/63179617-e6dc-4a07-b1a3-dc61d31543ed.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.2889006111111
  lat: 45.230988644444444
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000e4ada9e27cd25ec09d41e845929d46404feed2e17cd25ec086d10726929d46408f47bab07fd25ec00926edfc919d4640d1f12c9c7fd25ec07b01ac448f9d4640135dbcc47dd25ec016f4835f8f9d4640d29b40c77dd25ec05d4425bf8f9d4640389b33477bd25ec0f2310ee48f9d46400212a8597bd25ec050768e5c929d4640e4ada9e27cd25ec09d41e845929d4640
  bbox:
  - -123.2890436
  - 45.2309347
  - -123.2887743
  - 45.2310291
  index_anchor_offset_m: 0.73
---

# 90000285 — Cate, Asa F., Farm Ensemble

16900 NW. Baker Creek Rd., McMinnville, Yamhill County, Oregon.

Status **finished**. GERS `63179617-e6dc-4a07-b1a3-dc61d31543ed`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000285.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000285 Cate, Asa F., Farm Ensemble, McMinnville — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/90000285-Text.pdf`, `90000285-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Cate farm ensemble; house 2st balloon-frame T-plan gable boxed eaves shiplap, 2 brick chimneys, small 1-bay hipped porch on E facade chamfered posts/turned balustrade, bulls-eye window above porch, 1/1 sash (woodshed/barn separate); photos E facade porch/bulls-eye, S elevation

Model: bespoke script `pipeline/manual/90000285.py`, rooted in Overture footprint
63179617-e6dc-4a07-b1a3-dc61d31543ed (180 m2, Overture height 4.466159820556641 m, None floors,
match score 55.0). Eave 5.8 m, total 8.2 m, roof
gable, front azimuth 90 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/63179617-e6dc-4a07-b1a3-dc61d31543ed/` (model.gltf, 103913 bytes,
sha256 808a5b42481317ac..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/90000285.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/90000285-Text.pdf`), nomination photos viewed (`90000285-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: east facade small hipped porch and bulls-eye window missing; added 1-bay porch, round window and second brick chimney emphasis; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
