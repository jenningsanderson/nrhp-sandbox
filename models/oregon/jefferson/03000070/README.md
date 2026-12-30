---
nrhp_ref: '03000070'
nrhp_refs_all:
- '03000070'
name: Camp Sherman Community Hall
state: oregon
county: Jefferson
county_slug: jefferson
city: Camp Sherman
address: 13025 SW Camp Sherman Rd.
gers_id: 7807dea0-4495-45ab-9bb9-b34cf5931eef
status: held
publishable: false
held_reason: Footprint 319m2 19x16.7m rectangle vs nomination 34x56.5ft (10.4x17.2m,179m2); ~1.8x oversize
  width, needs rematch
lon: -121.6542503
lat: 44.4498018
eave_height_m: 3.6
total_height_m: 5.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000070.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000070.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000070
quality:
  verdict: held
  held_reason: Footprint 319m2 19x16.7m rectangle vs nomination 34x56.5ft (10.4x17.2m,179m2); ~1.8x oversize
    width, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **held** — Footprint 319m2 19x16.7m rectangle vs nomination
    34x56.5ft (10.4x17.2m,179m2); ~1.8x oversize width, needs rematch | Verdict: held — Footprint 319m2
    19x16.7m rectangle vs nomination 34x56.5ft (10.4x17.2m,179m2); ~1.8x oversize width, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/03000070.py
model_file: models/oregon/jefferson/models-by-gers/7807dea0-4495-45ab-9bb9-b34cf5931eef.gltf
index: models/oregon/jefferson/index.yaml
---

# 03000070 — Camp Sherman Community Hall

13025 SW Camp Sherman Rd., Camp Sherman, Jefferson County, Oregon.

Status **held** — held: Footprint 319m2 19x16.7m rectangle vs nomination 34x56.5ft (10.4x17.2m,179m2); ~1.8x oversize width, needs rematch. GERS `7807dea0-4495-45ab-9bb9-b34cf5931eef`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03000070.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Unseen elevations inferred from footprint bay rhythm; undocumented inference
- Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: **held** — Footprint 319m2 19x16.7m rectangle vs nomination 34x56.5ft (10.4x17.2m,179m2); ~1.8x oversize width, needs rematch | Verdict: held — Footprint 319m2 19x16.7m rectangle vs nomination 34x56.5ft (10.4x17.2m,179m2); ~1.8x oversize width, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**03000070 Camp Sherman Community Hall, Camp Sherman — manual model review (tranche 23)**

Verdict: **held** — Footprint 319m2 19x16.7m rectangle vs nomination 34x56.5ft (10.4x17.2m,179m2); ~1.8x oversize width, needs rematch

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/03000070-Text.pdf`, `03000070-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1949 Craftsman/Western Stick 1.5st 34x56.5ft low-pitch gable, dark-brown stained wood shingle siding, green standing-seam metal roof (orig shake), small W front porch double doors, large divided-light windows, tuff-stone chimney N side; photos dark hall in pines, W entry

Model: bespoke script `pipeline/manual/03000070.py`, rooted in Overture footprint
7807dea0-4495-45ab-9bb9-b34cf5931eef (319 m2, Overture height 4.85791540145874 m, None floors,
match score 55.0). Eave 3.6 m, total 5.8 m, roof
gable, front azimuth 270 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/7807dea0-4495-45ab-9bb9-b34cf5931eef/` (model.gltf, 54412 bytes,
sha256 a78cb50ae5b4378f..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/03000070.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: held — Footprint 319m2 19x16.7m rectangle vs nomination 34x56.5ft (10.4x17.2m,179m2); ~1.8x oversize width, needs rematch
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/03000070-Text.pdf`), nomination photos viewed (`03000070-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: fan roof read as hip and W porch invisible; true low gable overlay, small covered entry porch with double doors, tuff chimney emphasized; held confirmed; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
