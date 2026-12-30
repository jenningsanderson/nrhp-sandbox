---
nrhp_ref: 03001068
nrhp_refs_all:
- 03001068
name: New Imperial Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 400 SW Broadway
gers_id: 816410ac-18f7-4da9-af84-af412d613b32
status: finished
publishable: true
held_reason: null
lon: -122.6783724375
lat: 45.521052075
eave_height_m: 28.0
total_height_m: 30.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03001068.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03001068.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03001068
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/03001068.py
model_file: models/oregon/multnomah/models-by-gers/816410ac-18f7-4da9-af84-af412d613b32.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6783724375
  lat: 45.521052075
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000080000003f75070c6dab5ec0b6566aacb3c2464098ffeb376eab5ec053b70e69afc2464028507a956bab5ec095acd4fdadc24640e3c62de667ab5ec0ae6aa400acc2464025bcf37a66ab5ec08896862bb1c246400217bf8465ab5ec0099744acb4c24640b74f7dd66bab5ec0aee3ae14b8c246403f75070c6dab5ec0b6566aacb3c24640
  bbox:
  - -122.6786022
  - 45.5208741
  - -122.6780712
  - 45.5212427
  index_anchor_offset_m: 3.84
---

# 03001068 — New Imperial Hotel

400 SW Broadway, Portland, Multnomah County, Oregon.

Status **finished**. GERS `816410ac-18f7-4da9-af84-af412d613b32`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03001068.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**03001068 — New Imperial Hotel (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 9st Commercial New Imperial, L-plan 100ft legs, cream terra-cotta 2st base, buff brick upper with quoins, detailed top story, marquise entry; photo corner

Model: bespoke `pipeline/manual/03001068.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 1016 m2, GERS `816410ac-18f7-4da9-af84-af412d613b32`).
Eave 28.0 m, total 30.7 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
two-story terra-cotta base not distinguished; base band and arched entry added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/03001068.py`; packet `models/oregon/by-gers/816410ac-18f7-4da9-af84-af412d613b32/model.gltf` +
`metadata.json` (898341 bytes, sha256 4148057f2da0…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/03001068-Text.pdf`), nomination photos viewed (`03001068-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: azimuth to west/north corner, oversize arch + floating awning removed, cream terra-cotta 2-story base and top-story capital bands. Regenerated bespoke script (no procedural generator), render3 saved: render3.
