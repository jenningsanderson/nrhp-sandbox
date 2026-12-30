---
nrhp_ref: '90000840'
nrhp_refs_all:
- '90000840'
name: Gilliam and Bisbee Building
state: oregon
county: Morrow
county_slug: morrow
city: Heppner
address: SE corner of Main and May Sts.
gers_id: a64f93a8-74ce-4397-a5f2-070c4e472b4b
status: finished
publishable: true
held_reason: null
lon: -119.55312925714286
lat: 45.35320814285715
eave_height_m: 7.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000840.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000840.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000840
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
source_script: pipeline/manual/90000840.py
model_file: models/oregon/morrow/models-by-gers/a64f93a8-74ce-4397-a5f2-070c4e472b4b.gltf
index: models/oregon/morrow/index.yaml
anchor:
  lon: -119.55312925714286
  lat: 45.35320814285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000002c54ed8964e35dc05f7f129f3bad46401730dc146ae35dc07c22f4d83bad46402fcece586ae35dc0e8d5a5eb2ead4640eaebf99a65e35dc09bae27ba2ead4640c65a327d65e35dc0155c076234ad4640206118b064e35dc044e0a35934ad46402c54ed8964e35dc05f7f129f3bad4640
  bbox:
  - -119.5533659
  - 45.3529885
  - -119.5530114
  - 45.3533889
  index_anchor_offset_m: 8.27
---

# 90000840 — Gilliam and Bisbee Building

SE corner of Main and May Sts., Heppner, Morrow County, Oregon.

Status **finished**. GERS `a64f93a8-74ce-4397-a5f2-070c4e472b4b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000840.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000840 — Gilliam and Bisbee Building (Heppner)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/90000840-Text.pdf, 90000840-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2st commercial brick/stucco, flat roof, pilasters faux chimney caps, corbel courses, storefront, corner public facades; photo ornate 2st store block pilasters

Model: bespoke `pipeline/manual/90000840.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 1091 m2, GERS `a64f93a8-74ce-4397-a5f2-070c4e472b4b`).
Eave 7.6 m, total 8.4 m, roof `flat`, floors/opening rows 2,
front azimuth ~2deg. Features written in script: cornice, crests.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/90000840.py`; packet `models/oregon/by-gers/a64f93a8-74ce-4397-a5f2-070c4e472b4b/model.gltf` +
`metadata.json` (186624 bytes, sha256 fa14d90e62be…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/90000840-Text.pdf`), nomination photos viewed (`90000840-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: pilasters with faux chimney caps and corbel courses (Sec7/photo) read as small teeth; tall pilaster caps, corbel bands and storefront transom added, cresting retained as caps. Regenerated bespoke script (no procedural generator), render3 saved: render3.
