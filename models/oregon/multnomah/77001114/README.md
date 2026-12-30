---
nrhp_ref: '77001114'
nrhp_refs_all:
- '77001114'
name: West Hall
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 5000 N. Willamette Blvd.
gers_id: 64f693ca-b899-437e-b395-ec5c381a1a71
status: finished
publishable: true
held_reason: null
lon: -122.724527
lat: 45.5717681
eave_height_m: 15.0
total_height_m: 19.5
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/77001114.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/77001114.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/77001114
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
source_script: pipeline/manual/77001114.py
model_file: models/oregon/multnomah/models-by-gers/64f693ca-b899-437e-b395-ec5c381a1a71.gltf
index: models/oregon/multnomah/index.yaml
---

# 77001114 — West Hall

5000 N. Willamette Blvd., Portland, Multnomah County, Oregon.

Status **finished**. GERS `64f693ca-b899-437e-b395-ec5c381a1a71`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/77001114.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**77001114 — West Hall (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/77001114-Text.pdf, 77001114-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 4.5st Richardsonian Romanesque brick, stone ground floor, truncated hip, hipped dormers, pedimented entrance recessed arch, cylindrical towers conical caps flanking front + rear; first photo aerial, form from text

Model: bespoke `pipeline/manual/77001114.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 812 m2, GERS `64f693ca-b899-437e-b395-ec5c381a1a71`).
Eave 15.0 m, total 19.5 m, roof `hip`, floors/opening rows 5,
front azimuth ~316deg. Features written in script: towers2, pediment, archfront, dormers:3, stonebase.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/77001114.py`; packet `models/oregon/by-gers/64f693ca-b899-437e-b395-ec5c381a1a71/model.gltf` +
`metadata.json` (637602 bytes, sha256 1de837c3a054…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/77001114-Text.pdf`), nomination photos viewed (`77001114-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: cylindrical front towers with conical caps and pedimented recessed-arch entrance were barely visible; larger round towers, stone ground floor and entrance arch/pediment added per Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
