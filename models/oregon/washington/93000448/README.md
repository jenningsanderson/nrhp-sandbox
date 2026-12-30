---
nrhp_ref: '93000448'
nrhp_refs_all:
- '93000448'
name: Watkins, J. F., House
state: oregon
county: Washington
county_slug: washington
city: Portland
address: 5419 SW. Scholls Ferry Rd.
gers_id: 2290e6c8-0ba7-43e1-87f3-26341780324c
status: finished
publishable: true
held_reason: null
lon: -122.76057248181819
lat: 45.481092227272725
eave_height_m: 5.4
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000448.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000448.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000448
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
source_script: pipeline/manual/93000448.py
model_file: models/oregon/washington/models-by-gers/2290e6c8-0ba7-43e1-87f3-26341780324c.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.76057248181819
  lat: 45.481092227272725
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000003046240aadb05ec024a3b90496bd46400d118134adb05ec006b8205b96bd4640a7b805a6aeb05ec06c27a5fb94bd4640008e3d7baeb05ec0ba96da9c94bd464018fe1d9baeb05ec00d67237c94bd4640b33b495fadb05ec01530cbe891bd464060e1c913adb05ec07ae1ce8591bd4640a2917472abb05ec0a35a441493bd4640131ca89dabb05ec0859dbd8e93bd4640485ae0e1acb05ec0608d583096bd46403046240aadb05ec024a3b90496bd4640
  bbox:
  - -122.7606597
  - 45.4810035
  - -122.7604643
  - 45.481151
  index_anchor_offset_m: 1.48
---

# 93000448 — Watkins, J. F., House

5419 SW. Scholls Ferry Rd., Portland, Washington County, Oregon.

Status **finished**. GERS `2290e6c8-0ba7-43e1-87f3-26341780324c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000448.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000448 — Watkins, J. F., House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st Bungalow/Craftsman side-gable, full-width hip-roof front porch battened posts, dormers, multilight windows, shingled upper walls, west brick chimney; photo south front

Model: bespoke `pipeline/manual/93000448.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 137 m2, GERS `2290e6c8-0ba7-43e1-87f3-26341780324c`).
Eave 6.0 m, total 9.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
full-width porch too narrow; widened and dormers added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/93000448.py`; packet `models/oregon/by-gers/2290e6c8-0ba7-43e1-87f3-26341780324c/model.gltf` +
`metadata.json` (88561 bytes, sha256 441e76765ff4…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/93000448-Text.pdf`), nomination photos viewed (`93000448-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: eave/ridge lowered to 2-story side-gable bungalow scale, full-width hip porch widened/raised, dormers enlarged. Regenerated bespoke script (no procedural generator), render3 saved: render3.
