---
nrhp_ref: '82003737'
nrhp_refs_all:
- '82003737'
name: Farrar Building
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 351-373 State St.
gers_id: 35870537-669f-44ff-a3fb-6b20007007e7
status: finished
publishable: true
held_reason: null
lon: -123.03941835999998
lat: 44.94036592
eave_height_m: 5.6
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003737.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003737.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003737
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: rematch-lobe/merged assumptive, see matchEvidence
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: **held** — Footprint 941m2 L-plan 51.6x51.2m vs nomination
    ~82x80ft (610m2) square; merges adjacent mass, needs rematch | Verdict: held — Footprint 941m2 L-plan
    51.6x51.2m vs nomination ~82x80ft (610m2) square; merges adjacent mass, needs rematch independentReviewNote:
    same-agent critical judge second/third pass (depth 2/2); NOT independent review'
sculpt: sculpt.py
source_script: pipeline/manual/82003737.py
model_file: models/oregon/marion/models-by-gers/35870537-669f-44ff-a3fb-6b20007007e7.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.03941835999998
  lat: 44.94036592
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-jackson-marion/phase1.json
  footprint_wkb_hex: 01030000000100000005000000255ef98788c25ec0f5cf1d0e5c7846402e196c8f83c25ec01a0e959059784640c4995fcd81c25ec0347ff1b16078464097642eba86c25ec07a81a32e63784640255ef98788c25ec0f5cf1d0e5c784640
  bbox:
  - -123.0395832
  - 44.9402333
  - -123.0391725
  - 44.9405268
  index_anchor_offset_m: 3.59
---

# 82003737 — Farrar Building

351-373 State St., Salem, Marion County, Oregon.

Status **finished**. GERS `35870537-669f-44ff-a3fb-6b20007007e7`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003737.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

rematch-lobe/merged assumptive, see matchEvidence

## Gaps

- Shopfront detail simplified

## Judge / review summary

Review verdicts: Verdict: **held** — Footprint 941m2 L-plan 51.6x51.2m vs nomination ~82x80ft (610m2) square; merges adjacent mass, needs rematch | Verdict: held — Footprint 941m2 L-plan 51.6x51.2m vs nomination ~82x80ft (610m2) square; merges adjacent mass, needs rematch independentReviewNote: same-agent critical judge second/third pass (depth 2/2); NOT independent review

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003737 Farrar Building, Salem — manual model review (tranche 23)**

Verdict: **held** — Footprint 941m2 L-plan 51.6x51.2m vs nomination ~82x80ft (610m2) square; merges adjacent mass, needs rematch

Source: NPS nomination Text + Photos, cache-first sequential fetch
(`conflation/oregon/cache/82003737-Text.pdf`, `82003737-Photos.pdf`; see metadata
materials for stub/embedded/substitute labelling where applicable).
Section 7 read; nomination photos viewed (contact sheet / embedded Text pages).

Evidence: Sec7: Farrar 1st brick ~82x80ft square, 4 shop bays plate glass tile bulkheads recessed entries leaded transoms flat canopy, 5 pilasters, elaborate galvanized sheet-metal cornice arcade/frieze/cartouches, skylights; photos to verify

Model: bespoke script `pipeline/manual/82003737.py`, rooted in Overture footprint
37a3cab8-7168-4c05-acb1-a4edbe370f0c (941 m2, Overture height None m, 2 floors,
match score 55.0). Eave 5.2 m, total 6.0 m, roof
flat, front azimuth 200 deg. Features coded explicitly in the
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

Files: packet `models/oregon/by-gers/37a3cab8-7168-4c05-acb1-a4edbe370f0c/` (model.gltf, 101435 bytes,
sha256 29d4d0e9d53c7f6e..., metadata.json with held flags/evidence/materials);
script `pipeline/manual/82003737.py`; renders in ``.
Separate reviewer follows; render3/independent review not done by sculptor.

### Independent review (separate agent, did not sculpt)
Verdict: held — Footprint 941m2 L-plan 51.6x51.2m vs nomination ~82x80ft (610m2) square; merges adjacent mass, needs rematch
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/82003737-Text.pdf`), nomination photos viewed (`82003737-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: elaborate sheet-metal cornice arcade and flat canopy not legible; added canopy, five pilasters and arcade cornice band; held confirmed; length-weighted front-edge selection (tiny segments skipped) and render3 principal-front azimuth (render2 generally showed rear/side). Regenerated bespoke script (no procedural generator), render3 saved: render3.
