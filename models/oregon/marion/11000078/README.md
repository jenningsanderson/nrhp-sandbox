---
nrhp_ref: '11000078'
nrhp_refs_all:
- '11000078'
name: Drake, June D., House
state: oregon
county: Marion
county_slug: marion
city: Silverton
address: 409 S Water St
gers_id: 04b1c872-c149-4084-a6d7-8108cef0209b
status: held
publishable: false
held_reason: Footprint 3063m2 82.6x75.1m whole-block polygon vs 1.5st house; needs rematch/split
lon: -122.782595
lat: 45.0051005
eave_height_m: 5.2
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000078
quality:
  verdict: held
  held_reason: Footprint 3063m2 82.6x75.1m whole-block polygon vs 1.5st house; needs rematch/split
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **held** — Footprint 3063m2 82.6x75.1m whole-block polygon
    vs 1.5st house; needs rematch/split | Verdict: held — Footprint 3063m2 82.6x75.1m whole-block polygon
    vs 1.5st house; needs rematch/split'
sculpt: sculpt.py
source_script: pipeline/manual/11000078.py
model_file: models/oregon/marion/models-by-gers/04b1c872-c149-4084-a6d7-8108cef0209b.gltf
index: models/oregon/marion/index.yaml
---

# 11000078 — Drake, June D., House

409 S Water St, Silverton, Marion County, Oregon.

Status **held** — held: Footprint 3063m2 82.6x75.1m whole-block polygon vs 1.5st house; needs rematch/split. GERS `04b1c872-c149-4084-a6d7-8108cef0209b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000078.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Unseen elevations inferred from footprint bay rhythm; undocumented inference
- Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: **held** — Footprint 3063m2 82.6x75.1m whole-block polygon vs 1.5st house; needs rematch/split | Verdict: held — Footprint 3063m2 82.6x75.1m whole-block polygon vs 1.5st house; needs rematch/split

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**11000078 Drake, June D., House, Silverton — manual model review (tranche 23)**

Verdict: **held** — Footprint 3063m2 82.6x75.1m whole-block polygon vs 1.5st house; needs rematch/split

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/11000078-Text.pdf`, `11000078-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Queen Anne 1.5st side-gable main + forward gable S half of W(SW) front, porch N half turned posts, canted bay ground S hipped bay roof, gabled dormer over porch, weatherboard/shingle granite foundation, 1st gabled addition S; photos embedded in Text (Photos fetch failed placeholder)

Model: bespoke script `pipeline/manual/11000078.py`, rooted in Overture footprint
04b1c872-c149-4084-a6d7-8108cef0209b (3063 m2, Overture height 9.222939491271973 m, None floors,
match score 55.0). Eave 5.2 m, total 8.4 m, roof
gable, front azimuth 240 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/04b1c872-c149-4084-a6d7-8108cef0209b/` (model.gltf, 501208 bytes,
sha256 cc0753943200b7b9..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/11000078.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: held — Footprint 3063m2 82.6x75.1m whole-block polygon vs 1.5st house; needs rematch/split
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/11000078-Text.pdf`), nomination photos viewed (`11000078-Photos.pdf`, embedded Text photos), render2 compared with photo/text.
Largest discrepancy fix: whole-block footprint flattened house form; forward gable, canted bay, porch and gabled dormer emphasized from embedded photos; held confirmed; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
