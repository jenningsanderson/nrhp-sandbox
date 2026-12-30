---
nrhp_ref: '12000081'
nrhp_refs_all:
- '12000081'
name: Cottage Grove Armory
state: oregon
county: Lane
county_slug: lane
city: Cottage Grove
address: 628 East Washington Ave.
gers_id: aa30599c-55b8-4627-9000-b18ccc676e46
status: finished
publishable: true
held_reason: null
lon: -123.061267975
lat: 43.79668031
eave_height_m: 8
total_height_m: 13.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000081.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000081.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000081
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable manual model (sculptor review; independent review
    is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate
    agent)'
sculpt: sculpt.py
source_script: pipeline/manual/12000081.py
model_file: models/oregon/lane/models-by-gers/aa30599c-55b8-4627-9000-b18ccc676e46.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.061267975
  lat: 43.79668031
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000014000000f172c751efc35ec041fa8106f6e5454050920953efc35ec04e10d0d8f2e545402f6f0ed7eac35ec0fb1175d5f2e54540054f2157eac35ec0e9ee3a1bf2e54540a68e9fd7e9c35ec05415bfcef2e545407d6eb257e9c35ec054fb1983f3e54540d0df3ab5e9c35ec04276830df4e54540a67796c5e9c35ec0f4aa2924f4e5454053793bc2e9c35ec0c8d11c59f9e545408819d0c1e9c35ec0df556a51fae545405f9a22c0e9c35ec02a85e574fee545405f9a22c0e9c35ec0c5d3e1d7fee545402f1686c8e9c35ec0c5d3e1d7fee545407b061e29ecc35ec0ef528fd9fee54540e6464728ecc35ec0ee7a698a00e6454045d61a4aedc35ec0833a408b00e64540aa6add61eec35ec018fa168c00e6454074ca4862eec35ec0bfcef2e1fee5454068d4d74eefc35ec0bfcef2e1fee54540f172c751efc35ec041fa8106f6e54540
  bbox:
  - -123.0614822
  - 43.796451
  - -123.0611171
  - 43.7968917
  index_anchor_offset_m: 7.43
---

# 12000081 — Cottage Grove Armory

628 East Washington Ave., Cottage Grove, Lane County, Oregon.

Status **finished**. GERS `aa30599c-55b8-4627-9000-b18ccc676e46`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000081.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Separate Photos PDF not digitized; embedded Text photos viewed
- Unseen elevations inferred plain from footprint; secondary bay rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**12000081 — Cottage Grove Armory (Cottage Grove, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1931 Art Deco cast-concrete armory: gabled gymnasium with lower flat-roof L wrapping S/E, square SE entrance tower at 45deg, N stage tower, tall paired 6/6 windows, chevron terracotta frieze; photos embedded in Text viewed

Model: Overture footprint/GERS `aa30599c-55b8-4627-9000-b18ccc676e46` roots shape/orientation/size; eave 8 m, total 13.5 m; model bbox approx 29.6 x 49.1 m plan, 13.5 m high. Packet `models/oregon/by-gers/aa30599c-55b8-4627-9000-b18ccc676e46/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Separate Photos PDF not digitized; embedded Text photos viewed; Unseen elevations inferred plain from footprint; secondary bay rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/12000081.py`, render1, render2, `models/oregon/by-gers/aa30599c-55b8-4627-9000-b18ccc676e46/model.gltf`, `models/oregon/by-gers/aa30599c-55b8-4627-9000-b18ccc676e46/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and embedded nomination photos in Text PDF viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: SE entrance tower raised, arched entrance + chevron frieze band added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
