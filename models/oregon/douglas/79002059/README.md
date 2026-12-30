---
nrhp_ref: '79002059'
nrhp_refs_all:
- '79002059'
name: U.S. Post Office
state: oregon
county: Douglas
county_slug: douglas
city: Roseburg
address: 704 SE Cass Ave.
gers_id: 3efbdfd9-84da-421f-bc2f-d59bec1c5c16
status: finished
publishable: true
held_reason: null
lon: -123.34631902000001
lat: 43.20871488
eave_height_m: 8.6
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002059.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002059.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002059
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
source_script: pipeline/manual/79002059.py
model_file: models/oregon/douglas/models-by-gers/3efbdfd9-84da-421f-bc2f-d59bec1c5c16.gltf
index: models/oregon/douglas/index.yaml
anchor:
  lon: -123.34631902000001
  lat: 43.20871488
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000025e021d62cd65ec097a7188cb69a45405d363ae727d65ec0818b5fc2b29a4540220db8f825d65ec02b61b719b89a4540b4160be82ad65ec0d53c47e4bb9a454025e021d62cd65ec097a7188cb69a4540
  bbox:
  - -123.3464866
  - 43.2085803
  - -123.3460676
  - 43.208859
  index_anchor_offset_m: 3.44
---

# 79002059 — U.S. Post Office

704 SE Cass Ave., Roseburg, Douglas County, Oregon.

Status **finished**. GERS `3efbdfd9-84da-421f-bc2f-d59bec1c5c16`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002059.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002059 — U.S. Post Office (Roseburg)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1916 U.S. Post Office 2 stories+basement flat roof, cream face brick Flemish bond, sandstone/granite trim, 5-bay south facade tall stilted-arch windows, pilasters Roman Doric capitals, denticulated cornice, parapet balustrade; photos south/east

Model: bespoke `pipeline/manual/79002059.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 566 m2, GERS `3efbdfd9-84da-421f-bc2f-d59bec1c5c16`).
Eave 8.6 m, total 9.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
arched openings/cornice too subtle; enlarged arch front and bands. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/79002059.py`; packet `models/oregon/by-gers/3efbdfd9-84da-421f-bc2f-d59bec1c5c16/model.gltf` +
`metadata.json` (163263 bytes, sha256 81df8206591b…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/79002059-Text.pdf), nomination photos viewed (79002059-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth to south Cass Ave facade (render2 showed rear/side); central arched entry narrowed/tallened, south 5-bay stilted-arch windows made arched and wider.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
