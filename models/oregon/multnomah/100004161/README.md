---
nrhp_ref: '100004161'
nrhp_refs_all:
- '100004161'
name: Amundsen, Roy E. and Hildur L., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Gresham
address: 477 NW. Overlook Ave.
gers_id: 7e0d0298-ae11-4dc1-9bec-4be1455ff8af
status: finished
publishable: true
held_reason: null
lon: -122.44288981290322
lat: 45.500881032258064
eave_height_m: 2.75
total_height_m: 4.15
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004161.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004161.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004161
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/100004161.py
model_file: models/oregon/multnomah/models-by-gers/7e0d0298-ae11-4dc1-9bec-4be1455ff8af.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.44288981290322
  lat: 45.500881032258064
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000001f000000b007ee9b569c5ec0321b09d91ec0464063258ba0569c5ec0315d88d51fc04640d34d6210589c5ec0c61c5fd61fc04640140fde0d589c5ec019b95d1e21c04640cd5ce0f2589c5ec05a7ad91b21c04640c13bf9f4589c5ec0436c55b71fc04640f0a5f0a0599c5ec06deb02b91fc046409da7959d599c5ec0e44fafef1ec046401a53b0c6599c5ec00ecf5cf11ec04640c65455c3599c5ec00ee9013d1ec04640386ff7cd589c5ec00ee9013d1ec04640cd2ecece589c5ec009bc38961cc046404a67bb9d589c5ec0e03c8b941cc046405688a29b589c5ec057fd5b131cc04640373e4970599c5ec0c23d85121cc0464061bdf671599c5ec0103d29931ac046405b2ed10f599c5ec07b7d52921ac04640ead1af08599c5ec0b20c16f318c046407944e0a3599c5ec0b20c16f318c04640fc81bc68599c5ec08803328518c04640f0d69efe589c5ec05f84848318c046405b17c8fd589c5ec0239ae55718c046409ec7725c579c5ec0239ae55718c046405c06f75e579c5ec081de65d01ac04640fd1763bb569c5ec081de65d01ac04640b63aefb5569c5ec021e461461dc04640bcc91418579c5ec021e461461dc046409e6b4e14579c5ec050aa7d3a1ec046407aac74d2569c5ec0e569543b1ec04640034b64d5569c5ec0c7dadfd91ec04640b007ee9b569c5ec0321b09d91ec04640
  bbox:
  - -122.4429795
  - 45.5007429
  - -122.4427862
  - 45.5010107
  index_anchor_offset_m: 2.61
---

# 100004161 — Amundsen, Roy E. and Hildur L., House

477 NW. Overlook Ave., Gresham, Multnomah County, Oregon.

Status **finished**. GERS `7e0d0298-ae11-4dc1-9bec-4be1455ff8af`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100004161.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Carport enclosed within Overture footprint: shown as dark recess+stone wall, not truly open; clerestory slight pitch as slab; total height est. above Overture 3.4 (chimney)
- Render1->2 + independent-review render3 recorded in REVIEW.md

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100004161 Amundsen House — REVIEW**

Status: **publishable**

Evidence: Text read; Photos .bad/not digitized — SUBSTITUTE Oregon Heritage/Wikipedia labelled. 1961 Wrightian/Usonian flat intersecting roofs, cedar board-batten, floor-ceiling/clerestory glass, sandstone chimney, S carport stone wall.

Iteration (render1 -> render2, vs photo/text): Render1 clerestory glass box read as blue roof slab -> cedar volume + glass side panels + wider cap. Render2 horizontal flat-roof Usonian massing.

Gaps/held: Carport enclosed in footprint shown as dark recess; heights est. above Overture 3.4. Not held — footprint matches queue evidence.

Script: `pipeline/manual/100004161.py` · Renders: render1, render2

### Independent review (render3)

Reviewer did not sculpt this model. Verdict: **publishable** (held preserved: false).

Re-read cache Text pp.4-7 (scanned PDF, rendered pages; Photos .bad, substitute labelled). Text: clerestory windows on all facades between intersecting flat rooflines, sandstone chimney N of recessed E entry, S carport stone wall, 83x50ft. Render2 largest defect: solid cedar clerestory box. Fixed: glass clerestory band all round with trim piers, walls-only so cap paints correctly. Render3 viewed: glass band reads under clerestory cap. Footprint width ~50ft matches text; N-S extent longer than 83ft text figure (carport/shed inclusion unclear) but point-in + exact address; not held, gap noted.

Renders: render1, render2, render3
