---
nrhp_ref: '85001181'
nrhp_refs_all:
- '85001181'
name: Daue, Alexander, House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 1095 S. Saginaw St.
gers_id: 3a42a1ed-c263-4a6b-bbbd-29855191a6a3
status: held
publishable: false
held_reason: Footprint 799m2 L-plan 44.7x24.8m vs single Craftsman house+verandah in Sec7/photos; merges
  adjacent masses, needs rematch/split
lon: -123.0443728
lat: 44.9315648
eave_height_m: 6.6
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/85001181.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/85001181.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/85001181
quality:
  verdict: held
  held_reason: Footprint 799m2 L-plan 44.7x24.8m vs single Craftsman house+verandah in Sec7/photos; merges
    adjacent masses, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **held** — Footprint 799m2 L-plan 44.7x24.8m vs single Craftsman
    house+verandah in Sec7/photos; merges adjacent masses, needs rematch/split | Verdict: held — Footprint
    799m2 L-plan 44.7x24.8m vs single Craftsman house+verandah in Sec7/photos; merges adjacent masses,
    needs rematch/split'
sculpt: sculpt.py
source_script: pipeline/manual/85001181.py
model_file: models/oregon/marion/models-by-gers/3a42a1ed-c263-4a6b-bbbd-29855191a6a3.gltf
index: models/oregon/marion/index.yaml
---

# 85001181 — Daue, Alexander, House

1095 S. Saginaw St., Salem, Marion County, Oregon.

Status **held** — held: Footprint 799m2 L-plan 44.7x24.8m vs single Craftsman house+verandah in Sec7/photos; merges adjacent masses, needs rematch/split. GERS `3a42a1ed-c263-4a6b-bbbd-29855191a6a3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/85001181.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Unseen elevations inferred from footprint bay rhythm; undocumented inference
- Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: **held** — Footprint 799m2 L-plan 44.7x24.8m vs single Craftsman house+verandah in Sec7/photos; merges adjacent masses, needs rematch/split | Verdict: held — Footprint 799m2 L-plan 44.7x24.8m vs single Craftsman house+verandah in Sec7/photos; merges adjacent masses, needs rematch/split

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**85001181 Daue, Alexander, House, Salem — manual model review (tranche 23)**

Verdict: **held** — Footprint 799m2 L-plan 44.7x24.8m vs single Craftsman house+verandah in Sec7/photos; merges adjacent masses, needs rematch/split

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/85001181-Text.pdf`, `85001181-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1907-08 Craftsman 2.5st clapboard large 2st rect surrounded 3 sides raised 1st verandah Doric columns half-hip, low bellcast hip roof, E dormer, squared bay S, sleeping porch SE 2nd; photos SE verandah/bay/dormer

Model: bespoke script `pipeline/manual/85001181.py`, rooted in Overture footprint
3a42a1ed-c263-4a6b-bbbd-29855191a6a3 (799 m2, Overture height 6.744699001312256 m, None floors,
match score 55.0). Eave 6.6 m, total 9.4 m, roof
hip, front azimuth 180 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/3a42a1ed-c263-4a6b-bbbd-29855191a6a3/` (model.gltf, 210316 bytes,
sha256 a4479391fc77dd03..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/85001181.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: held — Footprint 799m2 L-plan 44.7x24.8m vs single Craftsman house+verandah in Sec7/photos; merges adjacent masses, needs rematch/split
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/85001181-Text.pdf`), nomination photos viewed (`85001181-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: three-side verandah/dormer/squared bay undersized on merged footprint; enlarged verandah roof/columns, E dormer and S bay; held confirmed; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
