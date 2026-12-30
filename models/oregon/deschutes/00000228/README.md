---
nrhp_ref: 00000228
nrhp_refs_all:
- 00000228
name: Hamilton, Benjamin, House
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 552 NW State St.
gers_id: 0918a2f0-ce77-43d2-8650-a3efa0a814c2
status: held
publishable: false
held_reason: Footprint 329m2 complex diagonal 29.7x22.4m vs bungalow (basement 23.5x26.5ft) + separate
  garage; merges house/garage/adjacent, needs rematch/split
lon: -121.3207287
lat: 44.0573316
eave_height_m: 3.4
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000228.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000228.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000228
quality:
  verdict: held
  held_reason: Footprint 329m2 complex diagonal 29.7x22.4m vs bungalow (basement 23.5x26.5ft) + separate
    garage; merges house/garage/adjacent, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **held** — Footprint 329m2 complex diagonal 29.7x22.4m vs
    bungalow (basement 23.5x26.5ft) + separate garage; merges house/garage/adjacent, needs rematch/split
    | Verdict: held — Footprint 329m2 complex diagonal 29.7x22.4m vs bungalow (basement 23.5x26.5ft) +
    separate garage; merges house/garage/adjacent, needs rematch/split'
sculpt: sculpt.py
source_script: pipeline/manual/00000228.py
model_file: models/oregon/deschutes/models-by-gers/0918a2f0-ce77-43d2-8650-a3efa0a814c2.gltf
index: models/oregon/deschutes/index.yaml
---

# 00000228 — Hamilton, Benjamin, House

552 NW State St., Bend, Deschutes County, Oregon.

Status **held** — held: Footprint 329m2 complex diagonal 29.7x22.4m vs bungalow (basement 23.5x26.5ft) + separate garage; merges house/garage/adjacent, needs rematch/split. GERS `0918a2f0-ce77-43d2-8650-a3efa0a814c2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000228.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Unseen elevations inferred from footprint bay rhythm; undocumented inference
- Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: **held** — Footprint 329m2 complex diagonal 29.7x22.4m vs bungalow (basement 23.5x26.5ft) + separate garage; merges house/garage/adjacent, needs rematch/split | Verdict: held — Footprint 329m2 complex diagonal 29.7x22.4m vs bungalow (basement 23.5x26.5ft) + separate garage; merges house/garage/adjacent, needs rematch/split

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**00000228 Hamilton, Benjamin, House, Bend — manual model review (tranche 23)**

Verdict: **held** — Footprint 329m2 complex diagonal 29.7x22.4m vs bungalow (basement 23.5x26.5ft) + separate garage; merges house/garage/adjacent, needs rematch/split

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/00000228-Text.pdf`, `00000228-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Craftsman double-front-gable bungalow clapboard, A-frame eave brackets exposed rafter tails front porch, blond brick chimney, large triplet windows 12/1 flanked 6/1, 9/1 sash, garage rear separate 12x18ft; photos to verify front

Model: bespoke script `pipeline/manual/00000228.py`, rooted in Overture footprint
0918a2f0-ce77-43d2-8650-a3efa0a814c2 (329 m2, Overture height 6.138310432434082 m, None floors,
match score 55.0). Eave 3.4 m, total 6.4 m, roof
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

Files: packet `models/oregon/by-gers/0918a2f0-ce77-43d2-8650-a3efa0a814c2/` (model.gltf, 93941 bytes,
sha256 149af9d2cae6e5da..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/00000228.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: held — Footprint 329m2 complex diagonal 29.7x22.4m vs bungalow (basement 23.5x26.5ft) + separate garage; merges house/garage/adjacent, needs rematch/split
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/00000228-Text.pdf`), nomination photos viewed (`00000228-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: double front gables and porch hidden under roof mass; added twin gable pediments, front porch and tall blond-brick chimney; held confirmed; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
