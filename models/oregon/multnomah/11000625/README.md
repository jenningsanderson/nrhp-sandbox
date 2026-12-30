---
nrhp_ref: '11000625'
nrhp_refs_all:
- '11000625'
name: Powers, Ira F., Warehouse and Factory
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 123 NE. 3rd Ave.
gers_id: 850a84b5-dd8f-407e-8453-d18b1f106f05
status: finished
publishable: true
held_reason: null
lon: -122.6630074
lat: 45.52406188
eave_height_m: 12.6
total_height_m: 18.1
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000625.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000625.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000625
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
source_script: pipeline/manual/11000625.py
model_file: models/oregon/multnomah/models-by-gers/850a84b5-dd8f-407e-8453-d18b1f106f05.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6630074
  lat: 45.52406188
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000466689296caa5ec06fb5f3a21bc34640c5feb27b72aa5ec0577325a71bc346407833599272aa5ec02bea82b009c346402203d42f6caa5ec0016bd5ae09c34640466689296caa5ec06fb5f3a21bc34640
  bbox:
  - -122.6632429
  - 45.523733
  - -122.6628517
  - 45.5242814
  index_anchor_offset_m: 6.77
---

# 11000625 — Powers, Ira F., Warehouse and Factory

123 NE. 3rd Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `850a84b5-dd8f-407e-8453-d18b1f106f05`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000625.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- Photos PDF not digitized (PNG placeholder); embedded photos in nomination Text PDF viewed

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**11000625 — Powers, Ira F., Warehouse and Factory (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1925 Commercial Style warehouse/factory, painted concrete, flat roof/parapet, cast-stone trim, 3 stories east/5 west on slope, 200x100ft, central east 2-story mass above parapet (former water tank), regular multi-light steel sash; embedded photos east/south/west

Model: bespoke `pipeline/manual/11000625.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 1844 m2, GERS `850a84b5-dd8f-407e-8453-d18b1f106f05`).
Eave 15.5 m, total 18.1 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
central east mass too low vs photo; raised tower block above parapet. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/11000625.py`; packet `models/oregon/by-gers/850a84b5-dd8f-407e-8453-d18b1f106f05/model.gltf` +
`metadata.json` (495362 bytes, sha256 0c84593e6119…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/11000625-Text.pdf), embedded exterior photos in Text PDF viewed (Photos PDF placeholder), render2 compared, render3 saved.
- Largest discrepancy fixed: east facade corrected 5 rows->3 stories (eave 15.5->12.6m, top panel rows removed on east), central 20ft tower mass raised to 18.1m total above parapet per Sec7/photos; azimuth east/south.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
