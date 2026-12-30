---
nrhp_ref: 05000853
nrhp_refs_all:
- 05000853
name: Parsons, John and Elsie, House
state: oregon
county: Washington
county_slug: washington
city: Forest Grove
address: 1825 Mountain View Ln.
gers_id: 509a9243-0b60-4559-9b5e-2f0277bae7c5
status: finished
publishable: true
held_reason: null
lon: -123.07560552
lat: 45.51781654
eave_height_m: 4.4
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000853.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000853.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000853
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
source_script: pipeline/manual/05000853.py
model_file: models/oregon/washington/models-by-gers/509a9243-0b60-4559-9b5e-2f0277bae7c5.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -123.07560552
  lat: 45.51781654
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000000a3ce6f2d5c45ec01ee1b4e045c246409efbbcf3d5c45ec0d436b4b74ac246407a05fde0d7c45ec03f77ddb64ac24640e54526e0d7c45ec08921dedf45c246400a3ce6f2d5c45ec01ee1b4e045c24640
  bbox:
  - -123.0756762
  - 45.5177574
  - -123.0755584
  - 45.5179052
  index_anchor_offset_m: 1.87
---

# 05000853 — Parsons, John and Elsie, House

1825 Mountain View Ln., Forest Grove, Washington County, Oregon.

Status **finished**. GERS `509a9243-0b60-4559-9b5e-2f0277bae7c5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000853.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05000853 — Parsons, John and Elsie, House (Forest Grove)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1.5st Craftsman hollow-concrete house, stucco first floor, shed dormers over side bays, full-width front porch central gable stickwork, tapered posts on piers, brick chimney; photo front

Model: bespoke `pipeline/manual/05000853.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 151 m2, GERS `509a9243-0b60-4559-9b5e-2f0277bae7c5`).
Eave 4.4 m, total 7.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
porch gable missing; central gablet and dormers added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/05000853.py`; packet `models/oregon/by-gers/509a9243-0b60-4559-9b5e-2f0277bae7c5/model.gltf` +
`metadata.json` (110607 bytes, sha256 34687f5c196d…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/05000853-Text.pdf`), nomination photos viewed (`05000853-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: porch raised to full-width 1-story porch height, central porch gable reduced, shed dormers enlarged, azimuth to front. Regenerated bespoke script (no procedural generator), render3 saved: render3.
