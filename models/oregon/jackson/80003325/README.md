---
nrhp_ref: '80003325'
nrhp_refs_all:
- '80003325'
name: Hover, George A., House
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 4192 Coleman Creek Rd.
gers_id: fbdef41b-4a11-451f-bdfc-94e1990fbb74
status: finished
publishable: true
held_reason: null
lon: -122.8411124
lat: 42.2637599
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003325.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003325.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003325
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
source_script: pipeline/manual/80003325.py
model_file: models/oregon/jackson/models-by-gers/fbdef41b-4a11-451f-bdfc-94e1990fbb74.gltf
index: models/oregon/jackson/index.yaml
---

# 80003325 — Hover, George A., House

4192 Coleman Creek Rd., Medford, Jackson County, Oregon.

Status **finished**. GERS `fbdef41b-4a11-451f-bdfc-94e1990fbb74`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003325.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003325 — Hover, George A., House (Medford)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/80003325-Text.pdf, 80003325-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 2.5st Queen Anne shiplap white dark trim, T-plan, east front polygonal wing + 2st porch/veranda north half, frontal gablets, cresting, 2 brick chimneys; photo gabled house polygonal bay porch

Model: bespoke `pipeline/manual/80003325.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 263 m2, GERS `fbdef41b-4a11-451f-bdfc-94e1990fbb74`).
Eave 6.8 m, total 9.8 m, roof `gable`, floors/opening rows 3,
front azimuth ~91deg. Features written in script: porch2, bay, gablets:2, crests, chimneys:2.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: gable fan torn on complex footprint replaced with hip mass. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/80003325.py`; packet `models/oregon/by-gers/fbdef41b-4a11-451f-bdfc-94e1990fbb74/model.gltf` +
`metadata.json` (194914 bytes, sha256 c6188b931e60…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/80003325-Text.pdf`), nomination photos viewed (`80003325-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: floating front-eave cresting and torn hip roof misread the steep cross-gabled Queen Anne; cresting removed, twin frontal gablets enlarged and two-story veranda posts/rail added per Sec7/photo. Regenerated bespoke script (no procedural generator), render3 saved: render3.
