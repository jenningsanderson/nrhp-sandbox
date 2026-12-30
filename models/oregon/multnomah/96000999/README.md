---
nrhp_ref: '96000999'
nrhp_refs_all:
- '96000999'
name: Corbett Brothers Auto Storage Garage
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 630 Pine, SW
gers_id: b56ccf8a-d35a-4d0a-a854-c79b9e980583
status: finished
publishable: true
held_reason: null
lon: -122.67747157500001
lat: 45.52229304166667
eave_height_m: 17.2
total_height_m: 18.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/96000999.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/96000999.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/96000999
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
source_script: pipeline/manual/96000999.py
model_file: models/oregon/multnomah/models-by-gers/b56ccf8a-d35a-4d0a-a854-c79b9e980583.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67747157500001
  lat: 45.52229304166667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000c000000c72c7b1258ab5ec0335f6facd5c24640fe5f1a2b56ab5ec0cfe1b5a6d4c24640d5e940d653ab5ec02ae0432eddc246407fbf982d59ab5ec076711b0de0c246408e2c4fd65eab5ec0d36de415e3c24640ec14ab0661ab5ec06add06b5dfc24640a4d5da4562ab5ec01f245525dbc24640b6cd9e1562ab5ec084317d0adbc24640e7d374875eab5ec04f24f323d9c24640605562435cab5ec0323f92edd7c24640ae57a2fd59ab5ec0c25bd6b3d6c24640c72c7b1258ab5ec0335f6facd5c24640
  bbox:
  - -122.6778731
  - 45.5221146
  - -122.676992
  - 45.5225551
  index_anchor_offset_m: 6.39
---

# 96000999 — Corbett Brothers Auto Storage Garage

630 Pine, SW, Portland, Multnomah County, Oregon.

Status **finished**. GERS `b56ccf8a-d35a-4d0a-a854-c79b9e980583`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/96000999.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**96000999 Corbett Brothers Auto Storage Garage, Portland — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/96000999-Text.pdf`, `96000999-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1925 Doyle ramp garage 5st RC two 50ft masses half-story offset, 1st ~20ft storefronts stone cable pilasters Corinthian capitals, industrial steel sash upper, corbel table roofline, Pine S facade 184ft central vehicle bays, curved Broadway W; photos N/W+E elevations, storefronts, regular sash grid

Model: bespoke script `pipeline/manual/96000999.py`, rooted in Overture footprint
b56ccf8a-d35a-4d0a-a854-c79b9e980583 (1873 m2, Overture height 14.2 m, 5 floors,
match score 55.0). Eave 17.2 m, total 18.0 m, roof
flat, front azimuth 180 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/b56ccf8a-d35a-4d0a-a854-c79b9e980583/` (model.gltf, 543911 bytes,
sha256 b0124f1e87884d5f..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/96000999.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/96000999-Text.pdf`), nomination photos viewed (`96000999-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: central vehicle bays and corbel table not legible, roof slab sloped; added large vehicle openings, pilasters/capitals band and parapet cap; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
