---
nrhp_ref: '99000782'
nrhp_refs_all:
- '99000782'
name: Cochran, William, Barn
state: oregon
county: Linn
county_slug: linn
city: Brownsville
address: 28485 Brownsville Rd.
gers_id: f236f04d-fe76-4102-84f7-c0ea9d74e7bc
status: finished
publishable: true
held_reason: null
lon: -122.98818860000002
lat: 44.4214198
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000782.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000782.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000782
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
source_script: pipeline/manual/99000782.py
model_file: models/oregon/linn/models-by-gers/f236f04d-fe76-4102-84f7-c0ea9d74e7bc.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -122.98818860000002
  lat: 44.4214198
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000006422a5d93cbf5ec07d04fef0f335464038d906ee40bf5ec07d04fef0f335464038d906ee40bf5ec0109546ccec3546406422a5d93cbf5ec0109546ccec3546406422a5d93cbf5ec07d04fef0f3354640
  bbox:
  - -122.988338
  - 44.421289
  - -122.988089
  - 44.421507
  index_anchor_offset_m: 3.12
---

# 99000782 — Cochran, William, Barn

28485 Brownsville Rd., Brownsville, Linn County, Oregon.

Status **finished**. GERS `f236f04d-fe76-4102-84f7-c0ea9d74e7bc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000782.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000782 Cochran, William, Barn, Brownsville — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/99000782-Text.pdf`, `99000782-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: ca1865 timber bank barn orig 48x60ft +13ft S bay +12ft W lean-to, low-pitch asymmetrical gable metal roof, vertical board siding painted red (metal on additions), N-S axis, bank access E+S, concrete foundation; photo long dark-red side, metal roof

Model: bespoke script `pipeline/manual/99000782.py`, rooted in Overture footprint
f236f04d-fe76-4102-84f7-c0ea9d74e7bc (480 m2, Overture height 3.8537189960479736 m, None floors,
match score 55.0). Eave 4.6 m, total 7.6 m, roof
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

Files: packet `models/oregon/by-gers/f236f04d-fe76-4102-84f7-c0ea9d74e7bc/` (model.gltf, 54928 bytes,
sha256 5dc0b41fc9acd3e5..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/99000782.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/99000782-Text.pdf`), nomination photos viewed (`99000782-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: roof read as flat slab and bank-barn doors missing; true low gable overlay, large sliding doors and lean-to eave line; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
