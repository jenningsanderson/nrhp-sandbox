---
nrhp_ref: '91000066'
nrhp_refs_all:
- '91000066'
name: Doyle, A. E., Cottage
state: oregon
county: Tillamook
county_slug: tillamook
city: Nehalem
address: 37480 2nd St., Neahkahnie Beach
gers_id: afa52e42-5df8-4b70-84e7-a03738941ad6
status: finished
publishable: true
held_reason: null
lon: -123.9415685
lat: 45.7292388
eave_height_m: 3.6
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000066.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000066.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000066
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
source_script: pipeline/manual/91000066.py
model_file: models/oregon/tillamook/models-by-gers/afa52e42-5df8-4b70-84e7-a03738941ad6.gltf
index: models/oregon/tillamook/index.yaml
---

# 91000066 — Doyle, A. E., Cottage

37480 2nd St., Neahkahnie Beach, Nehalem, Tillamook County, Oregon.

Status **finished**. GERS `afa52e42-5df8-4b70-84e7-a03738941ad6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000066.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000066 Doyle, A. E., Cottage, Nehalem — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/91000066-Text.pdf`, `91000066-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1915 Doyle Arts&Crafts cottage rect plan hipped wood-shingle roofs, shingle+weatherboard natural finish, NW covered porch enclosed c1946, projecting bay mullioned windows N, large stone fireplace W, entry porch E, Neptune caryatid NW corner; photos to verify

Model: bespoke script `pipeline/manual/91000066.py`, rooted in Overture footprint
afa52e42-5df8-4b70-84e7-a03738941ad6 (205 m2, Overture height 5.5 m, None floors,
match score 55.0). Eave 3.6 m, total 6.2 m, roof
hip, front azimuth 300 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/afa52e42-5df8-4b70-84e7-a03738941ad6/` (model.gltf, 63597 bytes,
sha256 127208c758ba83d8..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/91000066.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/91000066-Text.pdf`), nomination photos viewed (`91000066-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: NW covered porch, mullioned bay and large W stone fireplace undersized; enlarged porch/bay and stone chimney; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
