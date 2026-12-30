---
nrhp_ref: '99000607'
nrhp_refs_all:
- '99000607'
name: Cobb, Samuel, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1314 SE 55th Ave.
gers_id: 84c85a08-453c-4414-a74e-1e6586925637
status: held
publishable: false
held_reason: Footprint 161m2 vs nomination ground plan 60.5x53ft (297m2); fragment of house, needs rematch
lon: -122.6053232
lat: 45.5130505
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000607.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000607.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000607
quality:
  verdict: held
  held_reason: Footprint 161m2 vs nomination ground plan 60.5x53ft (297m2); fragment of house, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-fragment
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **held** — Footprint 161m2 vs nomination ground plan 60.5x53ft
    (297m2); fragment of house, needs rematch | Verdict: held — Footprint 161m2 vs nomination ground plan
    60.5x53ft (297m2); fragment of house, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/99000607.py
model_file: models/oregon/multnomah/models-by-gers/84c85a08-453c-4414-a74e-1e6586925637.gltf
index: models/oregon/multnomah/index.yaml
---

# 99000607 — Cobb, Samuel, House

1314 SE 55th Ave., Portland, Multnomah County, Oregon.

Status **held** — held: Footprint 161m2 vs nomination ground plan 60.5x53ft (297m2); fragment of house, needs rematch. GERS `84c85a08-453c-4414-a74e-1e6586925637`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000607.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-fragment

## Gaps

- Unseen elevations inferred from footprint bay rhythm; undocumented inference
- Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: **held** — Footprint 161m2 vs nomination ground plan 60.5x53ft (297m2); fragment of house, needs rematch | Verdict: held — Footprint 161m2 vs nomination ground plan 60.5x53ft (297m2); fragment of house, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000607 Cobb, Samuel, House, Portland — manual model review (tranche 23)**

Verdict: **held** — Footprint 161m2 vs nomination ground plan 60.5x53ft (297m2); fragment of house, needs rematch

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/99000607-Text.pdf`, `99000607-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1911 Craftsman 2.5st weatherboard/shingled half-story ground plan 60.5x53ft, gabled wall dormer over W entrance, gabled pavilion+sunporch/balcony S, 3-bay entrance porch, pedimented gables wide eaves brackets bargeboards, oriel, 4 ashlar chimneys; photos W front + S pavilion/balcony

Model: bespoke script `pipeline/manual/99000607.py`, rooted in Overture footprint
84c85a08-453c-4414-a74e-1e6586925637 (161 m2, Overture height 8.2 m, 2 floors,
match score 55.0). Eave 6.8 m, total 10.4 m, roof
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

Files: packet `models/oregon/by-gers/84c85a08-453c-4414-a74e-1e6586925637/` (model.gltf, 98251 bytes,
sha256 b0a48eb4a2fe2e3a..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/99000607.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: held — Footprint 161m2 vs nomination ground plan 60.5x53ft (297m2); fragment of house, needs rematch
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/99000607-Text.pdf`), nomination photos viewed (`99000607-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: render2 rear plain block; W entrance gabled dormer, 3-bay porch, south pavilion/balcony and four ashlar chimneys added/emphasized; held confirmed; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
