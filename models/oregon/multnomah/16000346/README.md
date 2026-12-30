---
nrhp_ref: '16000346'
nrhp_refs_all:
- '16000346'
name: Hamlin, Charles Hunter, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Gresham
address: 1322 SE. 282nd Ave.
gers_id: ec7f17b8-8892-49ac-abf8-8ffbe6049705
status: held
publishable: false
held_reason: Footprint 684m2 L-plan 22.8x39.1m vs 1.5st house; merges barn/accessory masses, needs rematch/split
lon: -122.3735274
lat: 45.4867332
eave_height_m: 5.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/16000346.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/16000346.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/16000346
quality:
  verdict: held
  held_reason: Footprint 684m2 L-plan 22.8x39.1m vs 1.5st house; merges barn/accessory masses, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **held** — Footprint 684m2 L-plan 22.8x39.1m vs 1.5st house;
    merges barn/accessory masses, needs rematch/split | Verdict: held — Footprint 684m2 L-plan 22.8x39.1m
    vs 1.5st house; merges barn/accessory masses, needs rematch/split'
sculpt: sculpt.py
source_script: pipeline/manual/16000346.py
model_file: models/oregon/multnomah/models-by-gers/ec7f17b8-8892-49ac-abf8-8ffbe6049705.gltf
index: models/oregon/multnomah/index.yaml
---

# 16000346 — Hamlin, Charles Hunter, House

1322 SE. 282nd Ave., Gresham, Multnomah County, Oregon.

Status **held** — held: Footprint 684m2 L-plan 22.8x39.1m vs 1.5st house; merges barn/accessory masses, needs rematch/split. GERS `ec7f17b8-8892-49ac-abf8-8ffbe6049705`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/16000346.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Unseen elevations inferred from footprint bay rhythm; undocumented inference
- Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: **held** — Footprint 684m2 L-plan 22.8x39.1m vs 1.5st house; merges barn/accessory masses, needs rematch/split | Verdict: held — Footprint 684m2 L-plan 22.8x39.1m vs 1.5st house; merges barn/accessory masses, needs rematch/split

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**16000346 Hamlin, Charles Hunter, House, Gresham — manual model review (tranche 23)**

Verdict: **held** — Footprint 684m2 L-plan 22.8x39.1m vs 1.5st house; merges barn/accessory masses, needs rematch/split

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/16000346-Text.pdf`, `16000346-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Gothic Revival/Queen Anne 1.5st cross-gable steep front gable W, full-width hipped front porch spindlework turned posts brackets, enclosed sun porch S, N porch, drop siding shingle small gable, 2 corbelled chimneys, tall narrow 1/1; photos embedded in Text

Model: bespoke script `pipeline/manual/16000346.py`, rooted in Overture footprint
ec7f17b8-8892-49ac-abf8-8ffbe6049705 (684 m2, Overture height 10.4 m, None floors,
match score 55.0). Eave 5.0 m, total 8.8 m, roof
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

Files: packet `models/oregon/by-gers/ec7f17b8-8892-49ac-abf8-8ffbe6049705/` (model.gltf, 221979 bytes,
sha256 158034da52bcb4b9..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/16000346.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: held — Footprint 684m2 L-plan 22.8x39.1m vs 1.5st house; merges barn/accessory masses, needs rematch/split
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/16000346-Text.pdf`), nomination photos viewed (`16000346-Photos.pdf`, embedded Text photos), render2 compared with photo/text.
Largest discrepancy fix: steep front gable and full-width spindle porch undersized; added front gable pediment, porch posts/rail and two corbelled chimneys; held confirmed; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
