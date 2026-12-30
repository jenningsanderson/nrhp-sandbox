---
nrhp_ref: 08000182
nrhp_refs_all:
- 08000182
name: Churchill School
state: oregon
county: Baker
county_slug: baker
city: Baker City
address: 3451 Broadway
gers_id: 8236f020-25bd-42bf-a612-0b0f33a43a87
status: finished
publishable: true
held_reason: null
lon: -117.84935197647059
lat: 44.77774122352941
eave_height_m: 5.0
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/08000182.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/08000182.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/08000182
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/08000182.py
model_file: models/oregon/baker/models-by-gers/8236f020-25bd-42bf-a612-0b0f33a43a87.gltf
index: models/oregon/baker/index.yaml
anchor:
  lon: -117.84935197647059
  lat: 44.77774122352941
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000110000000bf20e4b5e765dc029626c7c81634640d04c8b555e765dc0ad4f39268b634640294af89452765dc01ec3633f8b634640d046ae9b52765dc0682e26ec91634640a39bb3f457765dc0d9733ee191634640509d58f157765dc0b15c250e8f6346403ee7131e59765dc0f21da10b8f6346406766c11f59765dc0098849b890634640e395da415b765dc021ca17b490634640efb6c13f5b765dc081aa76f28e634640e3ee62505c765dc0c36bf2ef8e6346406c8d52535c765dc01b07a8ba9163464022cc481861765dc08c4cc0af91634640992d591561765dc010655efd8e6346402786e46462765dc0bd6603fa8e63464045cda15662765dc059e60874816346400bf20e4b5e765dc029626c7c81634640
  bbox:
  - -117.8497555
  - 44.7773881
  - -117.8487904
  - 44.7778907
  index_anchor_offset_m: 31.53
---

# 08000182 — Churchill School

3451 Broadway, Baker City, Baker County, Oregon.

Status **finished**. GERS `8236f020-25bd-42bf-a612-0b0f33a43a87`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/08000182.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**08000182 — Churchill School (Baker City, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1926 Georgian Revival brick school, 1st over basement, hip shingle roof, pedimented columned S entrance, central cupola; 1963 W and 1972 E additions inside footprint; photos viewed

Model: Overture footprint/GERS `8236f020-25bd-42bf-a612-0b0f33a43a87` roots shape/orientation/size; eave 5.0 m, total 8.0 m; model bbox approx 76.9 x 56.0 m plan, 10.8 m high. Packet `models/oregon/by-gers/8236f020-25bd-42bf-a612-0b0f33a43a87/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/08000182.py`, render1, render2, `models/oregon/by-gers/8236f020-25bd-42bf-a612-0b0f33a43a87/model.gltf`, `models/oregon/by-gers/8236f020-25bd-42bf-a612-0b0f33a43a87/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: central cupola enlarged (r1.3->1.8, cap r2.1) per S elevation photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
