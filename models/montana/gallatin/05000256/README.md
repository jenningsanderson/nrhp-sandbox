---
nrhp_ref: '05000256'
nrhp_refs_all:
- '05000256'
name: Three Valleys State Bank
state: montana
county: Gallatin
county_slug: gallatin
city: Three Forks
address: 202 Main St.
gers_id: cd74df4f-b1a5-4027-beff-220ea6376b55
status: finished
publishable: true
held_reason: null
lon: -111.55274869999998
lat: 45.89291688
eave_height_m: 7.1
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000256.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000256.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000256
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Independent review recorded in judge_summary but no verdict or rubric scores; sculpting package verdict UNJUDGED (no JUDGE.md). Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/05000256.py
model_file: models/montana/gallatin/models-by-gers/cd74df4f-b1a5-4027-beff-220ea6376b55.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.55274869999998
  lat: 45.89291688
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000a0e293a95de35bc0d90759164cf246408be9f81e64e35bc0441a70f14bf246401a8dd71764e35bc01083af9e49f246402f8672a25de35bc0a57098c349f24640a0e293a95de35bc0d90759164cf24640
  bbox:
  - -111.5529859
  - 45.8928717
  - -111.55259
  - 45.892947
  index_anchor_offset_m: 10.5
---

# 05000256 — Three Valleys State Bank

202 Main St., Three Forks, Gallatin County, Montana.

Status **finished**. GERS `cd74df4f-b1a5-4027-beff-220ea6376b55`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000256.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05000256 Three Valleys State Bank — manual review**

Sources: nomination Text + Photos PDFs fetched cache-first sequentially, text read (pdftotext), photo pages rendered (pdftoppm) and viewed. Bespoke script `pipeline/manual/05000256.py`, footprint-rooted via `_batch2_builder.py`. No generic generator.

View compared: East facade + north elevation vs Photos 1-2.

### Iteration 1 -> 2
Render1 showed party-wall south side; re-aimed to east/north (az55), widened arched facade openings, thinned pilasters, greyer rusticated stone vs ochre brick. Symmetrical 3-bay arched stone lower / 3 tall brick upper, cornices+belt courses, north 7-bay arched row, flat roof, rear chimney now read as photo.

Renders: render1, render2 (painter-sort artifacts on some openings are render-only; glTF is double-sided).

### Remaining gaps / flags
Footprint 30.7m long vs 23.2m text (likely includes 1912 block) - flagged. Dentils/keystones simplified.

### Independent review 2026-12-24 — FIXED
Independent review read Text cache, viewed Photos 1-5 + render2. Largest discrepancies fixed in render3 (az125, east facade+north): rusticated stone lower was wrapped all around - now east facade only, north brick per text; north west-end door added (was 6 windows+1 door, text 5+2); invented south party-wall windows removed (blank); stepped-down west wall/roofline+cornice (1925 earthquake) added; freestanding tall chimney replaced by narrow concrete chimney attached to west wall; panel openings replace bowtie fan openings. Corrected mismatch explanation: excess footprint length is E-W, not the 1912 south half (that would widen N-S). Remaining: footprint length flagged, dentils/keystones simplified.
Render: render3 viewed and iterated (azimuth/painter-sort checks; glTF double-sided).
