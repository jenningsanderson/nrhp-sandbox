---
nrhp_ref: 00000469
nrhp_refs_all:
- 00000469
name: Willow Prairie Cabin
state: oregon
county: Jackson
county_slug: jackson
city: Butte Falls
address: FS Rd. 37 approx. 1.5 mi. N. of Butte Falls
gers_id: 5380223a-5a6b-4752-984e-d7abd708eaa8
status: finished
publishable: true
held_reason: null
lon: -122.39254409999998
lat: 42.40658156
eave_height_m: 2.8
total_height_m: 4.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000469.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000469.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000469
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
source_script: pipeline/manual/00000469.py
model_file: models/oregon/jackson/models-by-gers/5380223a-5a6b-4752-984e-d7abd708eaa8.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.39254409999998
  lat: 42.40658156
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000037c1374d1f995ec077c311ff0b34454078db3b5920995ec06ba5c63a0b344540373465a71f995ec0252d4b2a09344540f619619b1e995ec0c50a6def0934454037c1374d1f995ec077c311ff0b344540
  bbox:
  - -122.3925994
  - 42.4065297
  - -122.3924931
  - 42.4066161
  index_anchor_offset_m: 0.97
---

# 00000469 — Willow Prairie Cabin

FS Rd. 37 approx. 1.5 mi. N. of Butte Falls, Butte Falls, Jackson County, Oregon.

Status **finished**. GERS `5380223a-5a6b-4752-984e-d7abd708eaa8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000469.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**00000469 — Willow Prairie Cabin (Butte Falls)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, conflation/oregon/cache/00000469-Text.pdf, 00000469-Photos.pdf). Section 7 read and photos viewed before sculpting.

Evidence: Sec7: 1st peeled-log cabin ~18ft, gable shake roof south slope extends 5ft porch, log gable ends; photo log cabin gable porch overhang

Model: bespoke `pipeline/manual/00000469.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 46 m2, GERS `5380223a-5a6b-4752-984e-d7abd708eaa8`).
Eave 2.8 m, total 4.6 m, roof `gable`, floors/opening rows 1,
front azimuth ~154deg. Features written in script: porch, logbands.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fix for render2: window height scaled to floor height and brick chimney color corrected. Renders: render1,
render2.

Gaps: Fine ornament (brackets, cresting, patterned shingles/brick, signage) is
represented by bands/blocks, not literal detail. Palette from nomination
material/photo tone where photos are B/W.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/00000469.py`; packet `models/oregon/by-gers/5380223a-5a6b-4752-984e-d7abd708eaa8/model.gltf` +
`metadata.json` (42493 bytes, sha256 9e7a21b71454…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/00000469-Text.pdf`), nomination photos viewed (`00000469-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: floating porch slab was wrong: Sec7/photo show south roof slope extending 5ft as porch over log walls; porch slab removed, extended roof slope with log posts and log gable ends added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
