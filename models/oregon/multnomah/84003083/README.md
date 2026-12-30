---
nrhp_ref: '84003083'
nrhp_refs_all:
- '84003083'
name: Jewish Shelter Home
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 4133 SW Corbett Ave.
gers_id: 212b2f47-d4d7-4334-b7d9-7a766cf2eb11
status: finished
publishable: true
held_reason: null
lon: -122.67652576
lat: 45.49312884
eave_height_m: 6.8
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003083.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003083.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003083
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/84003083.py
model_file: models/oregon/multnomah/models-by-gers/212b2f47-d4d7-4334-b7d9-7a766cf2eb11.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.67652576
  lat: 45.49312884
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d2ce1f894dab5ec0d887500020bf46405b6d0f8c4dab5ec04a35fd231dbf4640041a11314aab5ec00f79701c1dbf46407b7b212e4aab5ec0318b9af91fbf4640d2ce1f894dab5ec0d887500020bf4640
  bbox:
  - -122.6766081
  - 45.4930759
  - -122.6764026
  - 45.4931641
  index_anchor_offset_m: 1.87
---

# 84003083 — Jewish Shelter Home

4133 SW Corbett Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `212b2f47-d4d7-4334-b7d9-7a766cf2eb11`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003083.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84003083 — Jewish Shelter Home (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Jewish Shelter Home rectangular 25x38ft full basement+2 floors+attic, bevel siding, full hip roof internal gutter, large east dormer Palladian window + small north dormer, L veranda east/south Tuscan columns, bay windows diamond panes, 2 brick chimneys, south sunroom addition, connected isolation hospital west hip; photos east/south

Model: bespoke `pipeline/manual/84003083.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 155 m2, GERS `212b2f47-d4d7-4334-b7d9-7a766cf2eb11`).
Eave 6.8 m, total 9.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
veranda/dormer underscaled; enlarged both. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/84003083.py`; packet `models/oregon/by-gers/212b2f47-d4d7-4334-b7d9-7a766cf2eb11/model.gltf` +
`metadata.json` (113375 bytes, sha256 0b23c45f8409…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/84003083-Text.pdf), nomination photos viewed (84003083-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: merged rectangle split into east house (full hip, large east dormer) and lower west isolation-hospital mass per Sec7/photos; L-veranda east+south, bay reduced.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
