---
nrhp_ref: '90000373'
nrhp_refs_all:
- '90000373'
name: Domes, Walter J., House
state: oregon
county: Polk
county_slug: polk
city: Rickreall
address: 8240 Pacific Hwy. W.
gers_id: 0eb520d0-def9-4e09-b34f-d96180388e10
status: finished
publishable: true
held_reason: null
lon: -123.20664402
lat: 45.05392726
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000373.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000373.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000373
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
source_script: pipeline/manual/90000373.py
model_file: models/oregon/polk/models-by-gers/0eb520d0-def9-4e09-b34f-d96180388e10.gltf
index: models/oregon/polk/index.yaml
anchor:
  lon: -123.20664402
  lat: 45.05392726
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000ee539ff53acd5ec0143d9578e5864640491e3e9f37cd5ec0eaebf99ae58646403d1460b337cd5ec083b8bc83e986464017ea55093bcd5ec0ac095861e9864640ee539ff53acd5ec0143d9578e5864640
  bbox:
  - -123.2067283
  - 45.0538779
  - -123.2065199
  - 45.0540013
  index_anchor_offset_m: 2.08
---

# 90000373 — Domes, Walter J., House

8240 Pacific Hwy. W., Rickreall, Polk County, Oregon.

Status **finished**. GERS `0eb520d0-def9-4e09-b34f-d96180388e10`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000373.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: **publishable | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000373 Domes, Walter J., House, Rickreall — manual model review (tranche 23)**

Verdict: **publishable**

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/90000373-Text.pdf`, `90000373-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: 1919 Craftsman 2.5st+basement square plan truncated hip, dormers all 4 elevations, large rounded wraparound porch N+W balustrade elephantine columns brick bases half-round pediments, porte cochere N, white w/ blue+burgundy trim (orig gray/white), front W; photos to verify porch/dormers

Model: bespoke script `pipeline/manual/90000373.py`, rooted in Overture footprint
0eb520d0-def9-4e09-b34f-d96180388e10 (213 m2, Overture height 7.101170539855957 m, None floors,
match score 55.0). Eave 6.8 m, total 9.8 m, roof
hip, front azimuth 270 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/0eb520d0-def9-4e09-b34f-d96180388e10/` (model.gltf, 107016 bytes,
sha256 472d48ee3e4d0238..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/90000373.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/90000373-Text.pdf`), nomination photos viewed (`90000373-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: rounded wraparound porch, porte cochere, half-round pediments and dormers on all elevations missing; added porch/porte-cochere block, pediment and dormers; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
