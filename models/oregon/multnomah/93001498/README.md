---
nrhp_ref: '93001498'
nrhp_refs_all:
- '93001498'
name: Clyde Hotel
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1022 SW. Starke St.
gers_id: 4394e353-c677-468e-8581-6994f4d371bb
status: held
publishable: false
held_reason: Footprint 806m2 bbox38x39m contradicts nomination 200x50ft (61x15m) rectangular plan; shape
  merges/rotates block, needs rematch
lon: -122.6825944
lat: 45.5221753
eave_height_m: 15.0
total_height_m: 16.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93001498.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93001498.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93001498
quality:
  verdict: held
  held_reason: Footprint 806m2 bbox38x39m contradicts nomination 200x50ft (61x15m) rectangular plan; shape
    merges/rotates block, needs rematch
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Held for rematch | Verdict: held'
sculpt: sculpt.py
source_script: pipeline/manual/93001498.py
model_file: models/oregon/multnomah/models-by-gers/4394e353-c677-468e-8581-6994f4d371bb.gltf
index: models/oregon/multnomah/index.yaml
---

# 93001498 — Clyde Hotel

1022 SW. Starke St., Portland, Multnomah County, Oregon.

Status **held** — held: Footprint 806m2 bbox38x39m contradicts nomination 200x50ft (61x15m) rectangular plan; shape merges/rotates block, needs rematch. GERS `4394e353-c677-468e-8581-6994f4d371bb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93001498.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- HELD: Footprint 806m2 bbox38x39m contradicts nomination 200x50ft (61x15m) rectangular plan; shape merges/rotates block, needs rematch

## Judge / review summary

Review verdicts: Verdict: Held for rematch | Verdict: held

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93001498 — Clyde Hotel (Portland)**

Verdict: Held for rematch
Held reason: Footprint 806m2 bbox38x39m contradicts nomination 200x50ft (61x15m) rectangular plan; shape merges/rotates block, needs rematch

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 4st Commercial Clyde Hotel, white brick, tripartite windows, belt coursing, terra-cotta/cast-stone cornice, parapet, 200x50ft; photo long street facade

Model: bespoke `pipeline/manual/93001498.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 806 m2, GERS `4394e353-c677-468e-8581-6994f4d371bb`).
Eave 15.0 m, total 16.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
belt courses/storefront added; shape-contradiction held flag retained. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/93001498.py`; packet `models/oregon/by-gers/4394e353-c677-468e-8581-6994f4d371bb/model.gltf` +
`metadata.json` (444575 bytes, sha256 4a2d1d88e7b1…).

### Independent review (separate agent, did not sculpt)
Verdict: held
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/93001498-Text.pdf`), nomination photos viewed (`93001498-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: held confirmed; floating awning removed, storefront arch + cornice band. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held confirmed: Footprint 806m2 bbox38x39m contradicts nomination 200x50ft (61x15m) rectangular plan; shape merges/rotates block, needs rematch
