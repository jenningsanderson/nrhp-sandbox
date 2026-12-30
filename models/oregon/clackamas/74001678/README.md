---
nrhp_ref: '74001678'
nrhp_refs_all:
- '74001678'
name: Holmes, William L., House
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 534 Holmes Lane
gers_id: 1f43322e-a91d-42fd-9108-1a8b854086c0
status: finished
publishable: true
held_reason: null
lon: -122.60105612222222
lat: 45.34159436666667
eave_height_m: 6.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001678.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001678.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001678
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
source_script: pipeline/manual/74001678.py
model_file: models/oregon/clackamas/models-by-gers/1f43322e-a91d-42fd-9108-1a8b854086c0.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.60105612222222
  lat: 45.34159436666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000035d99a0876a65ec0c98e8d40bcab4640936236b778a65ec076340ef5bbab4640a55afa8678a65ec0a2630795b8ab46409e978a8d79a65ec0ddf18178b8ab46403f613f7a79a65ec0965f611cb7ab464016759c9177a65ec0cc441152b7ab4640dbcf189c77a65ec05ae55311b8ab46407655fbcf75a65ec03dcca843b8ab464035d99a0876a65ec0c98e8d40bcab4640
  bbox:
  - -122.601169
  - 45.3415256
  - -122.6009407
  - 45.3416825
  index_anchor_offset_m: 3.68
---

# 74001678 — Holmes, William L., House

534 Holmes Lane, Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `1f43322e-a91d-42fd-9108-1a8b854086c0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001678.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001678 Holmes, William L., House, Oregon City — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/74001678-Text.pdf`, `74001678-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Holmes 1848 2.5st rect Classical Revival broad gable unbroken over double piazza front, lower 6 square columns center pair close, upper recessed porch 2 posts enclosed end bays, formal 6/6, ridge-end brick chimneys, shake siding; photos to verify front azimuth

Model: bespoke script `pipeline/manual/74001678.py`, rooted in Overture footprint
1f43322e-a91d-42fd-9108-1a8b854086c0 (208 m2, Overture height 5.021553993225098 m, None floors,
match score 55.0). Eave 6.2 m, total 9.4 m, roof
gable, front azimuth 0 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/1f43322e-a91d-42fd-9108-1a8b854086c0/` (model.gltf, 135118 bytes,
sha256 bbfe3497dc578253..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/74001678.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/74001678-Text.pdf`), nomination photos viewed (`74001678-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: double piazza columns/upper rail missing and roof warped; gable overlay, six square lower columns, upper recessed porch rail and ridge-end chimneys; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
