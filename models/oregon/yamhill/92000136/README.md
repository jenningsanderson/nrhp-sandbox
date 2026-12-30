---
nrhp_ref: '92000136'
nrhp_refs_all:
- '92000136'
name: Chambers, Joseph and Virginia, Farmstead
state: oregon
county: Yamhill
county_slug: yamhill
city: Newberg
address: 30295 N. OR 99W
gers_id: 54542116-6a68-4272-a8d7-693bf50ada2e
status: held
publishable: false
held_reason: Footprint 532m2 L-plan 28x27m vs primary dwelling mass in photos/Sec7; merges secondary farm
  mass, needs rematch/split
lon: -122.9271031
lat: 45.312838
eave_height_m: 5.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000136.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000136.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000136
quality:
  verdict: held
  held_reason: Footprint 532m2 L-plan 28x27m vs primary dwelling mass in photos/Sec7; merges secondary
    farm mass, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **held** — Footprint 532m2 L-plan 28x27m vs primary dwelling
    mass in photos/Sec7; merges secondary farm mass, needs rematch/split | Verdict: held — Footprint 532m2
    L-plan 28x27m vs primary dwelling mass in photos/Sec7; merges secondary farm mass, needs rematch/split'
sculpt: sculpt.py
source_script: pipeline/manual/92000136.py
model_file: models/oregon/yamhill/models-by-gers/54542116-6a68-4272-a8d7-693bf50ada2e.gltf
index: models/oregon/yamhill/index.yaml
---

# 92000136 — Chambers, Joseph and Virginia, Farmstead

30295 N. OR 99W, Newberg, Yamhill County, Oregon.

Status **held** — held: Footprint 532m2 L-plan 28x27m vs primary dwelling mass in photos/Sec7; merges secondary farm mass, needs rematch/split. GERS `54542116-6a68-4272-a8d7-693bf50ada2e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000136.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Unseen elevations inferred from footprint bay rhythm; undocumented inference
- Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: **held** — Footprint 532m2 L-plan 28x27m vs primary dwelling mass in photos/Sec7; merges secondary farm mass, needs rematch/split | Verdict: held — Footprint 532m2 L-plan 28x27m vs primary dwelling mass in photos/Sec7; merges secondary farm mass, needs rematch/split

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92000136 Chambers, Joseph and Virginia, Farmstead, Newberg — manual model review (tranche 23)**

Verdict: **held** — Footprint 532m2 L-plan 28x27m vs primary dwelling mass in photos/Sec7; merges secondary farm mass, needs rematch/split

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/92000136-Text.pdf`, `92000136-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1912 Craftsman primary dwelling 2st clapboard white w/ red composition roof, multi-gable clipped ends deep eaves purlins, 3 brick chimneys, 2 broad shed dormers, polygonal bay E, flat-roof porch half S facade paired columns + enclosed sunroom E half, 6/6 sash (carriage/barn/secondary separate); photo S elevation porch/dormers

Model: bespoke script `pipeline/manual/92000136.py`, rooted in Overture footprint
54542116-6a68-4272-a8d7-693bf50ada2e (532 m2, Overture height 5.437608242034912 m, None floors,
match score 55.0). Eave 5.6 m, total 8.4 m, roof
gable, front azimuth 180 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/54542116-6a68-4272-a8d7-693bf50ada2e/` (model.gltf, 181432 bytes,
sha256 71f5a06aa703b171..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/92000136.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: held — Footprint 532m2 L-plan 28x27m vs primary dwelling mass in photos/Sec7; merges secondary farm mass, needs rematch/split
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/92000136-Text.pdf`), nomination photos viewed (`92000136-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: broad shed dormers/flat porch/sunroom undersized; enlarged dormers, paired-column porch and enclosed sunroom bay; held confirmed; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
