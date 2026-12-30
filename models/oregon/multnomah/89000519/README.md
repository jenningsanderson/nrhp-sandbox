---
nrhp_ref: '89000519'
nrhp_refs_all:
- '89000519'
name: Wells, William Bittle, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1515 SW. Clifton St.
gers_id: e06d6da7-d388-4542-bb45-37d73253f06a
status: finished
publishable: true
held_reason: null
lon: -122.69316013157895
lat: 45.51102213684211
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000519.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000519.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000519
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/89000519.py
model_file: models/oregon/multnomah/models-by-gers/e06d6da7-d388-4542-bb45-37d73253f06a.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69316013157895
  lat: 45.51102213684211
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000013000000add804bd5cac5ec0942012746ac1464024db54385dac5ec03546eba86ac1464089d1730b5dac5ec064def4786bc14640112510655eac5ec0b794980c6cc14640f93e66b15eac5ec0d599d6016bc14640ac17e87f5eac5ec0296a1fe16ac14640f90db8535fac5ec01e108d9367c146404dfb41b85dac5ec001b562c966c1464035d07cce5dac5ec0e9e85d6166c14640dd007d6c5cac5ec079bdeab765c14640e9f351465cac5ec06638544266c146402ae67ba15bac5ec019e3c3ec65c14640b49e10f05aac5ec0bf6378ec67c146407e7445845aac5ec0d74922a067c14640e49b12b559ac5ec0b239bd416ac146402afd84b35bac5ec0bd851a2a6bc14640bf0177ea5bac5ec0ed7f80b56ac146405fdf98af5cac5ec0829b7bfe6ac14640add804bd5cac5ec0942012746ac14640
  bbox:
  - -122.6933183
  - 45.5109167
  - -122.6929753
  - 45.5111099
  index_anchor_offset_m: 1.12
---

# 89000519 — Wells, William Bittle, House

1515 SW. Clifton St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `e06d6da7-d388-4542-bb45-37d73253f06a`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000519.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000519 — Wells, William Bittle, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 3st Arts&Crafts 58x72ft S-plan, clinker brick 1st, cedar shingle 2nd, medium gable wide eaves 5 gable dormers, brick porch/terraces south, bow+segmental-arch windows SW, central double chimneys; photos south+west

Model: bespoke `pipeline/manual/89000519.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 342 m2, GERS `e06d6da7-d388-4542-bb45-37d73253f06a`).
Eave 7.2 m, total 10.4 m, roof `hip_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after
per-building fixes (roof form/centering, feature placement, chimney/dormer
seating, band/porch proportions as applicable). Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Separate reviewer follows;
render3/independent review not done by sculptor.


Files: script `pipeline/manual/89000519.py`; packet `models/oregon/by-gers/e06d6da7-d388-4542-bb45-37d73253f06a/model.gltf` +
`metadata.json` (147232 bytes, sha256 034382a2841a2479…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: Section 7: medium-pitch gable with wide eaves and 5 gable dormers, not a hip slab; main roof rebuilt as footprint gable.

Regenerated from bespoke `pipeline/manual/89000519.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
