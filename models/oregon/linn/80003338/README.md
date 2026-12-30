---
nrhp_ref: '80003338'
nrhp_refs_all:
- '80003338'
name: Albany Custom Mill
state: oregon
county: Linn
county_slug: linn
city: Albany
address: 213 Water St.
gers_id: b5c974fe-0771-4805-9f49-03fc369f95bb
status: held
publishable: false
held_reason: Footprint 389m2 bbox 25.3x19.2m vs nomination 34x60ft (10.4x18.3m,190m2); ~2x oversize merges
  adjacent mass, needs rematch
lon: -123.1074428
lat: 44.6380925
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003338.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003338.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003338
quality:
  verdict: held
  held_reason: Footprint 389m2 bbox 25.3x19.2m vs nomination 34x60ft (10.4x18.3m,190m2); ~2x oversize
    merges adjacent mass, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **held** — Footprint 389m2 bbox 25.3x19.2m vs nomination 34x60ft
    (10.4x18.3m,190m2); ~2x oversize merges adjacent mass, needs rematch | Verdict: held — Footprint 389m2
    bbox 25.3x19.2m vs nomination 34x60ft (10.4x18.3m,190m2); ~2x oversize merges adjacent mass, needs
    rematch'
sculpt: sculpt.py
source_script: pipeline/manual/80003338.py
model_file: models/oregon/linn/models-by-gers/b5c974fe-0771-4805-9f49-03fc369f95bb.gltf
index: models/oregon/linn/index.yaml
---

# 80003338 — Albany Custom Mill

213 Water St., Albany, Linn County, Oregon.

Status **held** — held: Footprint 389m2 bbox 25.3x19.2m vs nomination 34x60ft (10.4x18.3m,190m2); ~2x oversize merges adjacent mass, needs rematch. GERS `b5c974fe-0771-4805-9f49-03fc369f95bb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003338.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Unseen elevations inferred from footprint bay rhythm; undocumented inference
- Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: **held** — Footprint 389m2 bbox 25.3x19.2m vs nomination 34x60ft (10.4x18.3m,190m2); ~2x oversize merges adjacent mass, needs rematch | Verdict: held — Footprint 389m2 bbox 25.3x19.2m vs nomination 34x60ft (10.4x18.3m,190m2); ~2x oversize merges adjacent mass, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003338 Albany Custom Mill, Albany — manual model review (tranche 23)**

Verdict: **held** — Footprint 389m2 bbox 25.3x19.2m vs nomination 34x60ft (10.4x18.3m,190m2); ~2x oversize merges adjacent mass, needs rematch

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/80003338-Text.pdf`, `80003338-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1866 2.5st 34x60ft post&beam, gable corrugated-metal roof (orig wood shingle), wood-shingle walls, full-length S front porch formed by recessed S wall, 2/2 sash 2nd + 6/6 gable ends, faces S Water St; photos SW/SE front, long gable, porch posts, chimney

Model: bespoke script `pipeline/manual/80003338.py`, rooted in Overture footprint
b5c974fe-0771-4805-9f49-03fc369f95bb (389 m2, Overture height 6.528067111968994 m, None floors,
match score 55.0). Eave 6.2 m, total 9.4 m, roof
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

Files: packet `models/oregon/by-gers/b5c974fe-0771-4805-9f49-03fc369f95bb/` (model.gltf, 126053 bytes,
sha256 a36f9234bfb93e0f..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/80003338.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: held — Footprint 389m2 bbox 25.3x19.2m vs nomination 34x60ft (10.4x18.3m,190m2); ~2x oversize merges adjacent mass, needs rematch
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/80003338-Text.pdf`), nomination photos viewed (`80003338-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: full-length south porch was a shallow slab on the oversize footprint; deepened porch with posts/rail and gable-end sash, held confirmed; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
