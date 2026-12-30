---
nrhp_ref: '80003356'
nrhp_refs_all:
- '80003356'
name: Graf, Andreas, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Corbett
address: SE of Corbett
gers_id: 4b4bd660-19f5-42b2-9274-c701382a9d13
status: held
publishable: false
held_reason: Footprint 534m2 rectangle 38.5x14.4m vs house 30x40ft (111m2); merges farm buildings, needs
  rematch/split
lon: -122.2076073
lat: 45.5105846
eave_height_m: 5.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003356.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003356.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003356
quality:
  verdict: held
  held_reason: Footprint 534m2 rectangle 38.5x14.4m vs house 30x40ft (111m2); merges farm buildings, needs
    rematch/split
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **held** — Footprint 534m2 rectangle 38.5x14.4m vs house 30x40ft
    (111m2); merges farm buildings, needs rematch/split | Verdict: held — Footprint 534m2 rectangle 38.5x14.4m
    vs house 30x40ft (111m2); merges farm buildings, needs rematch/split'
sculpt: sculpt.py
source_script: pipeline/manual/80003356.py
model_file: models/oregon/multnomah/models-by-gers/4b4bd660-19f5-42b2-9274-c701382a9d13.gltf
index: models/oregon/multnomah/index.yaml
---

# 80003356 — Graf, Andreas, House

SE of Corbett, Corbett, Multnomah County, Oregon.

Status **held** — held: Footprint 534m2 rectangle 38.5x14.4m vs house 30x40ft (111m2); merges farm buildings, needs rematch/split. GERS `4b4bd660-19f5-42b2-9274-c701382a9d13`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003356.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Unseen elevations inferred from footprint bay rhythm; undocumented inference
- Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: **held** — Footprint 534m2 rectangle 38.5x14.4m vs house 30x40ft (111m2); merges farm buildings, needs rematch/split | Verdict: held — Footprint 534m2 rectangle 38.5x14.4m vs house 30x40ft (111m2); merges farm buildings, needs rematch/split

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003356 Graf, Andreas, House, Corbett — manual model review (tranche 23)**

Verdict: **held** — Footprint 534m2 rectangle 38.5x14.4m vs house 30x40ft (111m2); merges farm buildings, needs rematch/split

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/80003356-Text.pdf`, `80003356-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Carpenter Gothic/Queen Anne 1.5st doubled 30x40ft weatherboard stone foundation, veranda encircles 2/3 house 18 turned posts curved corners, tower w/ lightning rod, 5 gables sawn ornaments finials, gabled balcony, double bay; photos to verify

Model: bespoke script `pipeline/manual/80003356.py`, rooted in Overture footprint
4b4bd660-19f5-42b2-9274-c701382a9d13 (534 m2, Overture height 4.547122001647949 m, None floors,
match score 55.0). Eave 5.4 m, total 8.6 m, roof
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

Files: packet `models/oregon/by-gers/4b4bd660-19f5-42b2-9274-c701382a9d13/` (model.gltf, 181651 bytes,
sha256 12fac23900d70500..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/80003356.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: held — Footprint 534m2 rectangle 38.5x14.4m vs house 30x40ft (111m2); merges farm buildings, needs rematch/split
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/80003356-Text.pdf`), nomination photos viewed (`80003356-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: tower/veranda/gables undersized on merged farm footprint; enlarged tower with conical roof, encircling veranda posts/rail and gable pediment; held confirmed; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
