---
nrhp_ref: '90001516'
nrhp_refs_all:
- '90001516'
name: Reed, Samuel G., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2615 SW Vista Ave.
gers_id: 39f1f25e-a8cc-4a4a-a1d4-54527f86cac9
status: finished
publishable: true
held_reason: null
lon: -122.70327187777778
lat: 45.50870005555556
eave_height_m: 6.0
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90001516.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90001516.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90001516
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
source_script: pipeline/manual/90001516.py
model_file: models/oregon/multnomah/models-by-gers/39f1f25e-a8cc-4a4a-a1d4-54527f86cac9.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.70327187777778
  lat: 45.50870005555556
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000595cd20701ad5ec034130ce71ac1464077bd344500ad5ec0672ecb321fc1464028d2fd9c02ad5ec03dc38a0920c1464016084cf102ad5ec07f2e1a321ec146409f477b7203ad5ec050d88f5e1ec146400afbd1cb03ad5ec0451ca1551cc146404c04053903ad5ec039b69e211cc14640d5b9fd4d03ad5ec0fe6fdbad1bc14640595cd20701ad5ec034130ce71ac14640
  bbox:
  - -122.7033567
  - 45.5086335
  - -122.7031415
  - 45.5087902
  index_anchor_offset_m: 1.47
---

# 90001516 — Reed, Samuel G., House

2615 SW Vista Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `39f1f25e-a8cc-4a4a-a1d4-54527f86cac9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90001516.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90001516 — Reed, Samuel G., House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/90001516-Text.pdf, 90001516-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2st Craftsman wood shingles, side gable bracketed eaves, east front symmetrical door sidelights paired windows, shingle flare between floors; photo shingle house east front

Model: bespoke `pipeline/manual/90001516.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 191 m2, GERS `39f1f25e-a8cc-4a4a-a1d4-54527f86cac9`).
Eave 6.0 m, total 8.4 m, roof `gable`, floors/opening rows 2,
front azimuth ~104deg. Features written in script: bands, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/90001516.py`; packet `models/oregon/by-gers/39f1f25e-a8cc-4a4a-a1d4-54527f86cac9/model.gltf` +
`metadata.json` (87231 bytes, sha256 13e1e5d2b2e4…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/90001516-Text.pdf`), nomination photos viewed (`90001516-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: shingle flare between floors and bracketed eaves/entry were missing; flared shingle band, eave brackets and paneled entry with sidelights added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
