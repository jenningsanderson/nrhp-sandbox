---
nrhp_ref: '97000126'
nrhp_refs_all:
- '97000126'
name: Egan, H. Chandler and Alice B., House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 2620 Foothill Rd.
gers_id: f07dba37-6273-4160-a683-a8b7ad2d671c
status: finished
publishable: true
held_reason: null
lon: -122.82242613333334
lat: 42.35309543333333
eave_height_m: 3.8
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000126.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000126.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000126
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
source_script: pipeline/manual/97000126.py
model_file: models/oregon/jackson/models-by-gers/f07dba37-6273-4160-a683-a8b7ad2d671c.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.82242613333334
  lat: 42.35309543333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000ae4a22fba0b45ec0715d8cdc2e2d45408ad063efa0b45ec0865968e7342d45400c080841a2b45ec003d770ec342d4540a1c7de41a2b45ec0c15dac5e342d4540be0864c0a3b45ec0685a6265342d4540dc662ac4a3b45ec04057b66a322d45404d7b945ba4b45ec0fe953a6d322d4540f3774a62a4b45ec0e8d5a5eb2e2d4540ae4a22fba0b45ec0715d8cdc2e2d4540
  bbox:
  - -122.8225332
  - 42.3529926
  - -122.8223227
  - 42.3531776
  index_anchor_offset_m: 5.27
---

# 97000126 — Egan, H. Chandler and Alice B., House

2620 Foothill Rd., Medford, Jackson County, Oregon.

Status **finished**. GERS `f07dba37-6273-4160-a683-a8b7ad2d671c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000126.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000126 Egan, H. Chandler and Alice B., House, Medford — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/97000126-Text.pdf`, `97000126-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Arts&Crafts 1.5st wood-shingle siding white trim 29x62ft N-S, twin jerkinhead cross gables E entry face, single clipped gable W, shed porches E/W screened, 2 massive brick chimneys, river-rock stone foundation/walls, dark gray asphalt roof; photos to verify

Model: bespoke script `pipeline/manual/97000126.py`, rooted in Overture footprint
f07dba37-6273-4160-a683-a8b7ad2d671c (311 m2, Overture height 4.396968841552734 m, None floors,
match score 55.0). Eave 3.8 m, total 6.8 m, roof
gable, front azimuth 90 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/f07dba37-6273-4160-a683-a8b7ad2d671c/` (model.gltf, 73664 bytes,
sha256 077a09a0e9461648..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/97000126.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/97000126-Text.pdf`), nomination photos viewed (`97000126-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: twin jerkinhead cross gables and two massive brick chimneys missing (one small chimney); added cross-gable pediments, screened porch and second chimney; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
