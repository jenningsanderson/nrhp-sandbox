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
lon: -122.4428565
lat: 45.5008829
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
