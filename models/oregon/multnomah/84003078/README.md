---
nrhp_ref: '84003078'
nrhp_refs_all:
- '84003078'
name: Harlow, Fred, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Troutdale
address: 726 E. Columbia St.
gers_id: 10e27fc6-36bd-405c-b115-6a06f2fc94fd
status: finished
publishable: true
held_reason: null
lon: -122.38254653999999
lat: 45.53814588
eave_height_m: 6.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003078.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003078.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003078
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
source_script: pipeline/manual/84003078.py
model_file: models/oregon/multnomah/models-by-gers/10e27fc6-36bd-405c-b115-6a06f2fc94fd.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.38254653999999
  lat: 45.53814588
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000147afd497c985ec07c760a03e0c446404bde4ac079985ec0ce12094be1c44640a92803ac7a985ec0c086f1e4e4c446403d2421367d985ec0d92a1c9ce3c44640147afd497c985ec07c760a03e0c44640
  bbox:
  - -122.3826423
  - 45.5380863
  - -122.3824311
  - 45.5382353
  index_anchor_offset_m: 1.82
---

# 84003078 — Harlow, Fred, House

726 E. Columbia St., Troutdale, Multnomah County, Oregon.

Status **finished**. GERS `10e27fc6-36bd-405c-b115-6a06f2fc94fd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003078.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84003078 — Harlow, Fred, House (Troutdale)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/84003078-Text.pdf, 84003078-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2st white clapboard square plan, hip roof gradual all sides, north full covered porch, attic/basement; first photo page is historic engraving, form from text

Model: bespoke `pipeline/manual/84003078.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 167 m2, GERS `10e27fc6-36bd-405c-b115-6a06f2fc94fd`).
Eave 6.6 m, total 8.8 m, roof `hip`, floors/opening rows 2,
front azimuth ~340deg. Features written in script: porch_wide, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/84003078.py`; packet `models/oregon/by-gers/10e27fc6-36bd-405c-b115-6a06f2fc94fd/model.gltf` +
`metadata.json` (89457 bytes, sha256 d8a9a9058396…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/84003078-Text.pdf`), nomination photos viewed (`84003078-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: north full covered porch was a floating slab; porch posts/rail, attic dormer and basement band added per Sec7 (first photo is historic engraving, form from text). Regenerated bespoke script (no procedural generator), render3 saved: render3.
