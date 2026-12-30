---
nrhp_ref: '12000083'
nrhp_refs_all:
- '12000083'
name: Enterprise IOOF Hall
state: oregon
county: Wallowa
county_slug: wallowa
city: Enterprise
address: 105 NE 1st St.
gers_id: fe316df3-e5db-4b98-9cfd-4fbb34610f87
status: held
publishable: false
held_reason: Footprint 307m2 stepped 26.8x14.7m vs nomination 60x75ft (419m2) rectangle; shape/area mismatch,
  needs rematch
lon: -117.2771662
lat: 45.4278535
eave_height_m: 7.4
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000083
quality:
  verdict: held
  held_reason: Footprint 307m2 stepped 26.8x14.7m vs nomination 60x75ft (419m2) rectangle; shape/area
    mismatch, needs rematch
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-shape-mismatch
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: **held** — Footprint 307m2 stepped 26.8x14.7m vs nomination
    60x75ft (419m2) rectangle; shape/area mismatch, needs rematch | Verdict: held — Footprint 307m2 stepped
    26.8x14.7m vs nomination 60x75ft (419m2) rectangle; shape/area mismatch, needs rematch'
sculpt: sculpt.py
source_script: pipeline/manual/12000083.py
model_file: models/oregon/wallowa/models-by-gers/fe316df3-e5db-4b98-9cfd-4fbb34610f87.gltf
index: models/oregon/wallowa/index.yaml
---

# 12000083 — Enterprise IOOF Hall

105 NE 1st St., Enterprise, Wallowa County, Oregon.

Status **held** — held: Footprint 307m2 stepped 26.8x14.7m vs nomination 60x75ft (419m2) rectangle; shape/area mismatch, needs rematch. GERS `fe316df3-e5db-4b98-9cfd-4fbb34610f87`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000083.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-shape-mismatch

## Gaps

- Unseen elevations inferred from footprint bay rhythm; undocumented inference
- Fine ornament represented by bands/blocks, not literal detail; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: **held** — Footprint 307m2 stepped 26.8x14.7m vs nomination 60x75ft (419m2) rectangle; shape/area mismatch, needs rematch | Verdict: held — Footprint 307m2 stepped 26.8x14.7m vs nomination 60x75ft (419m2) rectangle; shape/area mismatch, needs rematch

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**12000083 Enterprise IOOF Hall, Enterprise — manual model review (tranche 23)**

Verdict: **held** — Footprint 307m2 stepped 26.8x14.7m vs nomination 60x75ft (419m2) rectangle; shape/area mismatch, needs rematch

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/12000083-Text.pdf`, `12000083-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Enterprise IOOF 2st+daylight basement 60x75ft red brick/concrete, W front 4 bays 5 pilasters stepped parapet central raised IOOF panel checkerboard Flemish panels, concrete lintels, S 5 bays parapet steps down E, barrel-vault roof concealed by parapets, brick chimney; photos embedded in Text

Model: bespoke script `pipeline/manual/12000083.py`, rooted in Overture footprint
fe316df3-e5db-4b98-9cfd-4fbb34610f87 (307 m2, Overture height 3.002720594406128 m, None floors,
match score 55.0). Eave 7.4 m, total 8.6 m, roof
barrel, front azimuth 270 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/fe316df3-e5db-4b98-9cfd-4fbb34610f87/` (model.gltf, 129833 bytes,
sha256 b2b8711dc976976d..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/12000083.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: held — Footprint 307m2 stepped 26.8x14.7m vs nomination 60x75ft (419m2) rectangle; shape/area mismatch, needs rematch
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/12000083-Text.pdf`), nomination photos viewed (`12000083-Photos.pdf`, embedded Text photos), render2 compared with photo/text.
Largest discrepancy fix: barrel vault exposed above parapet contrary to Sec7/embedded IOOF photos; flattened vault behind stepped parapet with central raised IOOF panel and pilasters; held confirmed; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
