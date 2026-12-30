---
nrhp_ref: '89001859'
nrhp_refs_all:
- '89001859'
name: Ladd Estate Company Model House
state: oregon
county: Clackamas
county_slug: clackamas
city: Lake Oswego
address: 432 Country Club Rd.
gers_id: 0f43c60e-9045-4fc8-9f7b-8792cc3345b0
status: finished
publishable: true
held_reason: null
lon: -122.67643402857142
lat: 45.42098701428571
eave_height_m: 4.6
total_height_m: 7.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89001859.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89001859.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89001859
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/89001859.py
model_file: models/oregon/clackamas/models-by-gers/0f43c60e-9045-4fc8-9f7b-8792cc3345b0.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.67643402857142
  lat: 45.42098701428571
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000086263f984aab5ec098df6932e3b54640fdfa7cef4aab5ec07f3b3f7be4b54640eb5b412e4cab5ec0cd4e50d4e3b546401bcc704d4bab5ec06ff66283e0b5464022646a5c49ab5ec0d4731c89e1b54640b1bf91e549ab5ec0b5b05d90e3b5464086263f984aab5ec098df6932e3b54640
  bbox:
  - -122.6765247
  - 45.4209141
  - -122.6763526
  - 45.4210352
  index_anchor_offset_m: 1.8
---

# 89001859 — Ladd Estate Company Model House

432 Country Club Rd., Lake Oswego, Clackamas County, Oregon.

Status **finished**. GERS `0f43c60e-9045-4fc8-9f7b-8792cc3345b0`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89001859.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89001859 — Ladd Estate Company Model House (Lake Oswego)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/89001859-Text.pdf, 89001859-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 1.5st English Cottage stucco, half-timber gable ends/dormers, steep gable ridge parallel street, north front, 11ft leaded diaper window stairhall wing, loggia SW; photo white cottage steep roof tall window

Model: bespoke `pipeline/manual/89001859.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 102 m2, GERS `0f43c60e-9045-4fc8-9f7b-8792cc3345b0`).
Eave 4.6 m, total 7.8 m, roof `gable`, floors/opening rows 2,
front azimuth ~70deg. Features written in script: gablets:2, halftimber, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/89001859.py`; packet `models/oregon/by-gers/0f43c60e-9045-4fc8-9f7b-8792cc3345b0/model.gltf` +
`metadata.json` (92103 bytes, sha256 60e433edf917…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/89001859-Text.pdf`), nomination photos viewed (`89001859-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: 11ft leaded diaper stairhall window and half-timber gable ends were missing; tall leaded window with diaper mullions and half-timber studs added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
