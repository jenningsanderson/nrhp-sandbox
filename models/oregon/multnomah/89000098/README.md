---
nrhp_ref: '89000098'
nrhp_refs_all:
- '89000098'
name: Bartman, Gustave, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1817 SE 12th
gers_id: d05bca16-8fe1-459f-a050-865e4fcd2b87
status: finished
publishable: true
held_reason: null
lon: -122.65395482
lat: 45.509757719999996
eave_height_m: 6.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000098.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000098.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000098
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
source_script: pipeline/manual/89000098.py
model_file: models/oregon/multnomah/models-by-gers/d05bca16-8fe1-459f-a050-865e4fcd2b87.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65395482
  lat: 45.509757719999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000008537b57dd9a95ec0872062de3ec146407916ce7fd9a95ec07fcd830541c146409038bfbcdba95ec0a347421141c14640a1759ec2dba95ec0455fe6e03ec146408537b57dd9a95ec0872062de3ec14640
  bbox:
  - -122.6540381
  - 45.5097311
  - -122.6538996
  - 45.5097982
  index_anchor_offset_m: 1.29
---

# 89000098 — Bartman, Gustave, House

1817 SE 12th, Portland, Multnomah County, Oregon.

Status **finished**. GERS `d05bca16-8fe1-459f-a050-865e4fcd2b87`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000098.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000098 — Bartman, Gustave, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/89000098-Text.pdf, 89000098-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2.5st cross-gable, bevelled shiplap, diamond/hex shingles in gables, east facade 2st polygonal bay + double porch, 2 corbelled chimneys, brick foundation; photo tall narrow house double porch bay

Model: bespoke `pipeline/manual/89000098.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 79 m2, GERS `d05bca16-8fe1-459f-a050-865e4fcd2b87`).
Eave 6.4 m, total 9.2 m, roof `gable`, floors/opening rows 3,
front azimuth ~90deg. Features written in script: porch2, bay, chimneys:2.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: front gable added (render1 read as pyramid). Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/89000098.py`; packet `models/oregon/by-gers/d05bca16-8fe1-459f-a050-865e4fcd2b87/model.gltf` +
`metadata.json` (133107 bytes, sha256 9a56bc1e799f…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/89000098-Text.pdf`), nomination photos viewed (`89000098-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: polygonal bay was a blank glass slab and double porch lacked posts/balustrade; bay window mullions, chamfered porch posts with brackets and upper balustrade added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
