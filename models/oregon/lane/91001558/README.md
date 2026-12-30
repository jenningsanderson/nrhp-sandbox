---
nrhp_ref: '91001558'
nrhp_refs_all:
- '91001558'
name: Cochran--Rice Farm Complex
state: oregon
county: Lane
county_slug: lane
city: Cottage Grove
address: 993 N. Lane St.
gers_id: 24cc7692-cef7-4584-b7bf-b1e4d56cd1b2
status: finished
publishable: true
held_reason: null
lon: -123.05315787267757
lat: 43.80491866738647
eave_height_m: 3.9
total_height_m: 6.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91001558.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91001558.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91001558
quality:
  verdict: finished
  held_reason: null
  iterations: 2
  confidence: medium
  provisional: false
  footprint_mismatch: footprint-oversize
  gaps_count: 1
  judge_summary: 'Review verdicts: Verdict: HELD — Footprint 183m2 vs house 30x46ft=128m2 + porches; oversize/merges
    complex mass, needs rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/91001558.py
model_file: models/oregon/lane/models-by-gers/24cc7692-cef7-4584-b7bf-b1e4d56cd1b2.gltf
index: models/oregon/lane/index.yaml
---

# 91001558 — Cochran--Rice Farm Complex

993 N. Lane St., Cottage Grove, Lane County, Oregon.

Status **finished**. GERS `24cc7692-cef7-4584-b7bf-b1e4d56cd1b2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91001558.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-oversize

## Gaps

- Oversize vs house plan labelled; complex barn/shed not modelled (main house only)

## Judge / review summary

Review verdicts: Verdict: HELD — Footprint 183m2 vs house 30x46ft=128m2 + porches; oversize/merges complex mass, needs rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91001558 — Cochran--Rice Farm Complex (Cottage Grove)**

Verdict: HELD — Footprint 183m2 vs house 30x46ft=128m2 + porches; oversize/merges complex mass, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/91001558-Text.pdf, 91001558-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: house c.1910 1.5st Bungalow 30x46ft, wood shingle siding, pavilion hip/gable roof E-W, projecting front/rear porches, raised concrete foundation; complex also barn/shed; photo Dr Pierce barn distant

Model: bespoke `pipeline/manual/91001558.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 183 m2, GERS `24cc7692-cef7-4584-b7bf-b1e4d56cd1b2`).
Eave 3.9 m, total 6.2 m, roof `hip`, floors/opening rows 2,
front azimuth ~28deg. Features written in script: porch, chimneys:1.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W. HELD: Footprint 183m2 vs house 30x46ft=128m2 + porches; oversize/merges complex mass, needs rematch
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/91001558.py`; packet `models/oregon/by-gers/24cc7692-cef7-4584-b7bf-b1e4d56cd1b2/model.gltf` +
`metadata.json` (86860 bytes, sha256 0441034ad118…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/91001558-Text.pdf`), nomination photos viewed (`91001558-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed (oversize footprint merges farm-complex mass); raised concrete foundation and projecting front porch posts per Sec7 added, barn not modelled as house; held flag retained. Regenerated bespoke script (no procedural generator), render3 saved: render3.
