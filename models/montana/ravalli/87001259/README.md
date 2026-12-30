---
nrhp_ref: '87001259'
nrhp_refs_all:
- '87001259'
name: Cramer, Martin, House
state: montana
county: Ravalli
county_slug: ravalli
city: Stevensville
address: 326 Groff La.
gers_id: 26df27a7-5504-4501-9ea9-e21ce1295a04
status: finished
publishable: true
held_reason: null
lon: -114.08159078571428
lat: 46.42535394285715
eave_height_m: 6.1
total_height_m: 9.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87001259.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87001259.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87001259
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/87001259.py
model_file: models/montana/ravalli/models-by-gers/26df27a7-5504-4501-9ea9-e21ce1295a04.gltf
index: models/montana/ravalli/index.yaml
anchor:
  lon: -114.08159078571428
  lat: 46.42535394285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000007000000fb4f487c38855cc0785ecf7c733647402f74db743a855cc060eeee5c733647409b86f24f3a855cc0981359106f364740e4e2039637855cc068bdce3c6f3647400774cbb337855cc05a03a5b272364740bf93bb7438855cc0a2c90fa672364740fb4f487c38855cc0785ecf7c73364740
  bbox:
  - -114.0816929
  - 46.4252644
  - -114.0815177
  - 46.4253994
  index_anchor_offset_m: 19.19
---

# 87001259 — Cramer, Martin, House

326 Groff La., Stevensville, Ravalli County, Montana.

Status **finished**. GERS `26df27a7-5504-4501-9ea9-e21ce1295a04`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87001259.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87001259 Cramer, Martin, House — manual review**

- GERS: `26df27a7-5504-4501-9ea9-e21ce1295a04`  City: Stevensville
- Script: `pipeline/manual/87001259.py`  Model: `models/montana/by-gers/26df27a7-5504-4501-9ea9-e21ce1295a04/model.gltf` (102143 bytes, 666 tris, eave 6.1m total 9.3m)
- Sources viewed: nomination Text PDF (Section 7 / inventory description, pdftotext) + Photos PDF pages rendered pdftoppm and viewed. Photos west/south + Sec7.
- Renders: render1, render2 (z-buffer review render in script; builder painter render had diagonal artifacts)

### Evidence
- Text: L 2st Mansard white/cream, dormers cutting eave, porch spans ell+balcony, roof skirt between stories, cottage window south, 1/1 windows
- Photos west/south: dormers, skirt, porch/balcony, plate window

### Iteration (render vs photo)
Render1: east view hid porch. Fixed: south/west azimuth porch+balcony posts, skirt, dormers, cottage window.
Render2 viewed and compared with nomination photo(s) above; largest discrepancies fixed. Remaining differences are simplification, not massing.

### Footprint / mismatch
Footprint L used as-is

### Gaps / inference (labeled)
- Mansard top simplified flat cap
- Ornament (brackets/dentils/cresting) simplified to bands
- Chimneys replaced 1983 per text; one shown

### Independent review 2026-12-24 — FIXED
- Sources re-read/re-viewed: nomination text cache `conflation/batch2/cache/87001259.pdf` + NPS Photos PDF (fetched, pages rendered and viewed) + render2 + script/metadata.
- Porch was west-only; photo4 shows porch+balcony on west part of south facade with cottage window exposed east. Added south porch segment + balcony/porch rails wrapping SW corner; dormer flat diamond caps -> gabled caps (text).
- Render3: render3 viewed against photo(s); metadata iterations=3, renders list updated.
