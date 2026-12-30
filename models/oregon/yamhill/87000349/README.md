---
nrhp_ref: '87000349'
nrhp_refs_all:
- '87000349'
name: Fletcher--Stretch House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 401 Oak St.
gers_id: 47bf519a-f211-47bd-a856-e1b3635a7f08
status: finished
publishable: true
held_reason: null
lon: -123.07950679999999
lat: 45.2224376
eave_height_m: 3.8
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000349.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000349.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000349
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
source_script: pipeline/manual/87000349.py
model_file: models/oregon/yamhill/models-by-gers/47bf519a-f211-47bd-a856-e1b3635a7f08.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.07950679999999
  lat: 45.2224376
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000b3d0ce6916c55ec07061dd78779c4640e945ed7e15c55ec05dc2a1b7789c464071c79bfc16c55ec014ae47e17a9c464053944be317c55ec0274d83a2799c4640b3d0ce6916c55ec07061dd78779c4640
  bbox:
  - -123.079583
  - 45.222396
  - -123.079437
  - 45.2225
  index_anchor_offset_m: 1.18
---

# 87000349 — Fletcher--Stretch House

401 Oak St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `47bf519a-f211-47bd-a856-e1b3635a7f08`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000349.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000349 — Fletcher--Stretch House (Dayton)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/87000349-Text.pdf, 87000349-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 1.5st Classic Revival vernacular clapboard 19x43ft, gable boxed eaves, centered door 2 windows, small flat porch chamfered posts, rear addition; photo white gable house

Model: bespoke `pipeline/manual/87000349.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 62 m2, GERS `47bf519a-f211-47bd-a856-e1b3635a7f08`).
Eave 3.8 m, total 6.0 m, roof `gable`, floors/opening rows 2,
front azimuth ~46deg. Features written in script: porch_small, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/87000349.py`; packet `models/oregon/by-gers/47bf519a-f211-47bd-a856-e1b3635a7f08/model.gltf` +
`metadata.json` (60355 bytes, sha256 21fd6855d9c0…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/87000349-Text.pdf`), nomination photos viewed (`87000349-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: 1.5-story house read as two full floors with blank gable; centered door with cap moldings, small flat porch posts and gable window emphasized per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
