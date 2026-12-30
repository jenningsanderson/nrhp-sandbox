---
nrhp_ref: '92000065'
nrhp_refs_all:
- '92000065'
name: Monroe State Bank Building
state: oregon
county: Benton
county_slug: benton
city: Monroe
address: 190 S. Fifth St.
gers_id: 60ac54c1-4f07-43fa-90b6-671cb2b1a07f
status: finished
publishable: true
held_reason: null
lon: -123.29740057142858
lat: 44.31514595714286
eave_height_m: 7.5
total_height_m: 9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000065.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000065.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000065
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
source_script: pipeline/manual/92000065.py
model_file: models/oregon/benton/models-by-gers/60ac54c1-4f07-43fa-90b6-671cb2b1a07f.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.29740057142858
  lat: 44.31514595714286
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000037397cd209d35ec068f9cb3857284640ba8d61a909d35ec0bde9f1d65428464050e3defc06d35ec0043a933655284640cd8ef92507d35ec01b8a96975728464026c0554307d35ec032cc6493572846403df94f9209d35ec039752f415728464037397cd209d35ec068f9cb3857284640
  bbox:
  - -123.2974745
  - 44.3150891
  - -123.2973015
  - 44.3151731
  index_anchor_offset_m: 1.92
---

# 92000065 — Monroe State Bank Building

190 S. Fifth St., Monroe, Benton County, Oregon.

Status **finished**. GERS `60ac54c1-4f07-43fa-90b6-671cb2b1a07f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000065.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred
- Colours from nomination materials; B&W photos do not document paint colour

## Judge / review summary

Review verdicts: Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here). | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92000065 — Monroe State Bank Building (Monroe, OR)**

Verdict: Publishable manual model (sculptor review; independent review is a separate later pass, not claimed here).

Source: Nomination Section 7 text read and nomination photos viewed (embedded in Text PDF where separate Photos PDF not digitized; see metadata materials).

Evidence: 1911 2st reinforced-concrete Monroe State Bank, incised stucco, decorative stepped parapet with name panel, Commercial Style, large ground display windows, three upper sash on S front; photos viewed

Model: Overture footprint/GERS `60ac54c1-4f07-43fa-90b6-671cb2b1a07f` roots shape/orientation/size; eave 7.5 m, total 9 m; model bbox approx 14.2 x 9.7 m plan, 8.2 m high. Packet `models/oregon/by-gers/60ac54c1-4f07-43fa-90b6-671cb2b1a07f/` (metadata.json + model.gltf only).

Iterations: render1 inspected against nomination photo/text; largest discrepancies fixed (facade azimuth/front edge, roof form/height, towers/porches/domes/bays/cornices and opening rhythm as applicable, plus any script errors); render2 is the final check.

Footprint check: polygon matches nominated building/complex massing sufficiently; additions/ensemble parts inside polygon noted in evidence/gaps where applicable.

Gaps: Unseen elevations inferred plain from footprint; principal-facade rhythm from nomination photo/text, secondary rhythm inferred; Colours from nomination materials; B&W photos do not document paint colour

Files: `pipeline/manual/92000065.py`, render1, render2, `models/oregon/by-gers/60ac54c1-4f07-43fa-90b6-671cb2b1a07f/model.gltf`, `models/oregon/by-gers/60ac54c1-4f07-43fa-90b6-671cb2b1a07f/metadata.json`.

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read and nomination photos viewed; render2 compared side-by-side with photo.
Largest discrepancy fix: stepped parapet + name panel pediment added, storefront bays widened. Regenerated bespoke script (no procedural generator), render3 saved: render3.
