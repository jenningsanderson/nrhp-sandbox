---
nrhp_ref: '01000130'
nrhp_refs_all:
- '01000130'
name: Ambruster, Frederick, Cottage
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 502 NE Tillamock
gers_id: 7adde8a5-a976-4d23-95e3-b345efe2e741
status: finished
publishable: true
held_reason: null
lon: -122.6604819818182
lat: 45.537652336363635
eave_height_m: 3.4
total_height_m: 6.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000130.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000130.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000130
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
source_script: pipeline/manual/01000130.py
model_file: models/oregon/multnomah/models-by-gers/7adde8a5-a976-4d23-95e3-b345efe2e741.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6604819818182
  lat: 45.537652336363635
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000d1329c7c44aa5ec0b771d586d4c4464059b44afa45aa5ec0b771d586d4c4464059b44afa45aa5ec0d5480158d3c446402fa8ca5246aa5ec0d5480158d3c4464065485f5246aa5ec03cbebd6bd0c44640127bb2ac45aa5ec03cbebd6bd0c44640127bb2ac45aa5ec007c5a05dcfc446404edeb6a544aa5ec09c84775ecfc446404edeb6a544aa5ec09c3cc0eecfc44640d1329c7c44aa5ec09c3cc0eecfc44640d1329c7c44aa5ec0b771d586d4c44640
  bbox:
  - -122.6605422
  - 45.5375783
  - -122.6604301
  - 45.5377358
  index_anchor_offset_m: 0.44
---

# 01000130 — Ambruster, Frederick, Cottage

502 NE Tillamock, Portland, Multnomah County, Oregon.

Status **finished**. GERS `7adde8a5-a976-4d23-95e3-b345efe2e741`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01000130.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**01000130 Ambruster, Frederick, Cottage, Portland — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/01000130-Text.pdf`, `01000130-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1898 Queen Anne cottage steep hip + clipped shingled front(N) gable, polygonal cut-away bay, recessed front porch turned/balustrade detail, beveled shiplap, brick foundation ~4ft, small W gable, rear shed addition; photos front porch/bay, raised brick base

Model: bespoke script `pipeline/manual/01000130.py`, rooted in Overture footprint
7adde8a5-a976-4d23-95e3-b345efe2e741 (134 m2, Overture height 6.0 m, None floors,
match score 55.0). Eave 3.4 m, total 6.6 m, roof
hip, front azimuth 0 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/7adde8a5-a976-4d23-95e3-b345efe2e741/` (model.gltf, 67570 bytes,
sha256 2cf643a345cc930c..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/01000130.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/01000130-Text.pdf`), nomination photos viewed (`01000130-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: front porch/bay were undersized vs photo; enlarged recessed porch with posts/rail and polygonal bay, clipped front gable retained; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
