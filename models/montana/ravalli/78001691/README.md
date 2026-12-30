---
nrhp_ref: '78001691'
nrhp_refs_all:
- '78001691'
name: Bass Mansion
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 216 N. College St.
gers_id: 3170c2e2-7b01-4687-bfe8-399b27f889bf
status: finished
publishable: true
held_reason: null
lon: -114.08969784666667
lat: 46.51207779333333
eave_height_m: 7.55
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78001691.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78001691.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78001691
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-tierB-threshold
  provisional: true
  footprint_mismatch: Footprint 332m2 complex polygon vs no documented dims; main+portico composed inside
    envelope, footprint may include porch/grounds features - not clearly wrong given mansion scale/address
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/78001691.py
model_file: models/montana/ravalli/models-by-gers/3170c2e2-7b01-4687-bfe8-399b27f889bf.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.08969784666667
  lat: 46.51207779333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 0103000000010000000f000000a0f8d62cbc855cc0ff13121f8e414740513bb2a8be855cc0db7faec78e414740da07b4cfbe855cc06aca04b28d414740802fe0c0bf855cc09aaac5f18d414740501e7123c0855cc03c0a21318b4147409ebe5422bf855cc08fac57ec8a4147403fcd2445bf855cc0b9e985f189414740e0f835edbd855cc05a571696894147405d763ef2bd855cc05a2904728941474052e5c5d3bc855cc007cf84268941474005ec59c6bc855cc025a07884894147406556ef70bb855cc05bcddf2989414740dcffb6ddba855cc0ac014a438d414740d5af743ebc855cc0c9d23da18d414740a0f8d62cbc855cc0ff13121f8e414740
  bbox:
  - -114.0898522
  - 46.511998
  - -114.0895304
  - 46.5121698
  index_anchor_offset_m: 21.9
---

# 78001691 — Bass Mansion

216 N. College St., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `3170c2e2-7b01-4687-bfe8-399b27f889bf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78001691.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

Footprint 332m2 complex polygon vs no documented dims; main+portico composed inside envelope, footprint may include porch/grounds features - not clearly wrong given mansion scale/address

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78001691 Bass Mansion — manual review**

- GERS: `3170c2e2-7b01-4687-bfe8-399b27f889bf`  City: Stevensville  Address: 216 N. College St.
- Script: `pipeline/manual/78001691.py`  Model: `models/montana/by-gers/3170c2e2-7b01-4687-bfe8-399b27f889bf/model.gltf` (188677 bytes, 1267 tris, eave 7.55m total 10.9m)
- Sources viewed: nomination Text PDF Section 7/description (pdftotext, cache `conflation/batch2/cache/78001691-Text.pdf`) + Photos PDF pages rendered and viewed (cache `conflation/batch2/cache/78001691-Photos.pdf`; Photos PDF p.1 west facade (p.2 caption)). No text-only/substitute: both PDFs fetched 200, cache-first sequential.
- Renders: render1, render2 in ``; iterations=2.
- Held: False (publishable)

### Evidence
- Text: 2st frame white lap, giant-order 6 quasi-Ionic columns pediment fanlight, vestibule+semicircular balcony, balanced west facade 2 windows/side/floor, south bay, hip cedar roof dormers N+S semicircular head, 3 chimneys (2 wide front), dentil cornice, sandstone foundation projecting w/ basement windows
- Photo west viewed: 4 free columns, pediment fanlight, balcony, white walls, hip roof

### Iteration (render vs photo)
Render1 hid west portico, chimneys oversized (reduced); render2 az205 west, z-buffer render (builder painter hid white columns/pediment): 4 free columns, pediment fanlight, balcony, dormer, sandstone foundation vs west photo. Columns thickened white-on-white.
Render2 viewed and compared with nomination photo(s); largest discrepancies fixed above. Remaining differences are simplification, not massing.

### Footprint / mismatch
Footprint 332m2 complex polygon vs no documented dims; main+portico composed inside envelope, footprint may include porch/grounds features - not clearly wrong given mansion scale/address

### Gaps / inference (labeled)
- Only west photo in nomination; side/rear fenestration from text plan narrative, labeled inference
- Dentil brackets/beveled transoms simplified; balcony semicircle approximated
- Height: 2st + raised foundation + hip/pediment from text/photo; Overture height 6.36m approx wall, ridge estimated

### Independent review tranche 4 (2026-12-27, reviewer did not sculpt)

- Verdict: **fixed** — publishable; cache text read (`conflation/batch2/cache/78001691-Text.pdf`), photos + render2 viewed, script/metadata challenged.
- Footprint fit: 332m2 complex polygon vs modeled ~244m2: inflated but not clearly wrong building
- Largest discrepancies fixed: Cornice/entablature slab tops removed; pediment+fanlight raised/clearer; Columns slimmed to photo proportions (were thickened white-on-white); Invented side fenestration reduced 4->3 bays; dormers enlarged; chimneys slimmed.
- Render3: render3 (az205, z-buffer via _independent_review_helpers.render_z; viewed and iterated — painter render hid columns/panels, prism segment bug fixed in _t4_helpers).
- Remaining gaps: Only west photo; side/rear fenestration remains inference; Footprint 332m2 vs modeled main+portico ~244m2; ML-inflated, mansion scale/address fit.
- Output: model.gltf 186048 bytes, 1243 tris, eave 7.55m total 10.6m; metadata iterations=3, independentReview+gaps recorded.
