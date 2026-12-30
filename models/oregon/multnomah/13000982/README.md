---
nrhp_ref: '13000982'
nrhp_refs_all:
- '13000982'
name: Rinehart Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3037-3041 N. Williams Ave.
gers_id: 610e85f1-10ee-4251-970d-d82313955d0c
status: finished
publishable: true
held_reason: null
lon: -122.66684244000001
lat: 45.5452316
eave_height_m: 7.6
total_height_m: 8.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000982.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000982.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000982
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 4
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/13000982.py
model_file: models/oregon/multnomah/models-by-gers/610e85f1-10ee-4251-970d-d82313955d0c.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.66684244000001
  lat: 45.5452316
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000a000000dd47c906adaa5ec00f666e19cbc54640db4fc6f8b0aa5ec074a1a822cbc54640222d3afeb0aa5ec023111ac1c6c546409ce50d8bacaa5ec0291609b7c6c54640fb04508cacaa5ec033fad170cac5464066176767acaa5ec086263f98cac546405af67f69acaa5ec05d31c802cbc5464037d8e5a5acaa5ec0c2c82654cbc54640079964e4acaa5ec0d90af54fcbc54640dd47c906adaa5ec00f666e19cbc54640
  bbox:
  - -122.6670528
  - 45.5451268
  - -122.6667727
  - 45.5452676
  index_anchor_offset_m: 7.81
---

# 13000982 — Rinehart Building

3037-3041 N. Williams Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `610e85f1-10ee-4251-970d-d82313955d0c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000982.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- Photos PDF 1-page placeholder; embedded photos in nomination Text PDF viewed

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**13000982 — Rinehart Building (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1910 two-part commercial block, 2 stories+basement, beige brick/cream brick+painted concrete trim, 50x70ft, east wood storefront plate glass+transoms, prominent corner turret, dentil parapet cornice, flat roof; embedded color photos NE corner

Model: bespoke `pipeline/manual/13000982.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 317 m2, GERS `610e85f1-10ee-4251-970d-d82313955d0c`).
Eave 7.6 m, total 8.9 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
corner turret underscaled; enlarged turret and storefront glazing. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/13000982.py`; packet `models/oregon/by-gers/610e85f1-10ee-4251-970d-d82313955d0c/model.gltf` +
`metadata.json` (111705 bytes, sha256 e07d1921f4f3…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/13000982-Text.pdf), embedded exterior photos in Text PDF viewed (Photos PDF placeholder), render2 compared, render3 saved.
- Largest discrepancy fixed: corner turret moved SE->NE corner (Williams/Monroe, footprint turret bump), spire lowered to parapet turret cap in photos; azimuth NE corner.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
