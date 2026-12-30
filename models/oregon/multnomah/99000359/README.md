---
nrhp_ref: '99000359'
nrhp_refs_all:
- '99000359'
name: McDougall, Alexander D., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3814 Northwest Thurman St.
gers_id: 1bbce657-34e3-492e-9afb-be44d4f2c042
status: finished
publishable: true
held_reason: null
lon: -122.7216678909091
lat: 45.53945433636363
eave_height_m: 8.0
total_height_m: 11.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000359.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000359.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000359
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
source_script: pipeline/manual/99000359.py
model_file: models/oregon/multnomah/models-by-gers/1bbce657-34e3-492e-9afb-be44d4f2c042.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.7216678909091
  lat: 45.53945433636363
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000a7e617ca2eae5ec046393d940dc546408e846c0f31ae5ec0fe9aac510fc54640706bc14131ae5ec08d9d4bcc0ec546406a0712ca31ae5ec0e62acc310fc54640bc47ecc932ae5ec0532faea70cc54640bec925442fae5ec0c50a6def09c54640f40d96fb2eae5ec04873bf9e0ac546400caf24792eae5ec0efe53e390ac546402a1087b62dae5ec071ec342d0cc5464041f0f8f62eae5ec047af06280dc54640a7e617ca2eae5ec046393d940dc54640
  bbox:
  - -122.7218499
  - 45.5393657
  - -122.7215401
  - 45.53953
  index_anchor_offset_m: 2.55
---

# 99000359 — McDougall, Alexander D., House

3814 Northwest Thurman St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `1bbce657-34e3-492e-9afb-be44d4f2c042`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000359.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000359 — McDougall, Alexander D., House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st Arts & Crafts McDougall house, hip roof intersecting north gable, brick basement/first, roughcast stucco half-timber gable, bellcast porch hood, east veranda, SE sun porch tapered columns; photo west front

Model: bespoke `pipeline/manual/99000359.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 237 m2, GERS `1bbce657-34e3-492e-9afb-be44d4f2c042`).
Eave 8.0 m, total 11.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
veranda/sun porch absent; porch, bay and gablet added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/99000359.py`; packet `models/oregon/by-gers/1bbce657-34e3-492e-9afb-be44d4f2c042/model.gltf` +
`metadata.json` (158197 bytes, sha256 fb1dc84ff99d…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/99000359-Text.pdf`), nomination photos viewed (`99000359-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: azimuth to west front, veranda narrowed, bay lowered, north gable reduced, brick basement/first band. Regenerated bespoke script (no procedural generator), render3 saved: render3.
