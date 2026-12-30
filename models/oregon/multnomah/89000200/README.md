---
nrhp_ref: '89000200'
nrhp_refs_all:
- '89000200'
name: Flatiron Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1223--1225 SW Stark St.
gers_id: 9573005e-1515-400d-ade1-6cd774181d58
status: finished
publishable: true
held_reason: null
lon: -122.68372536
lat: 45.52283536
eave_height_m: 8.2
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000200.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000200.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000200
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
source_script: pipeline/manual/89000200.py
model_file: models/oregon/multnomah/models-by-gers/9573005e-1515-400d-ade1-6cd774181d58.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68372536
  lat: 45.52283536
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000013286211c3ab5ec081da5ec1ecc24640c029070ec3ab5ec0bdb09014ecc24640e5ac99c6c0ab5ec02f8617e9eac24640dfa7aad0c0ab5ec0330f05d8ecc2464013286211c3ab5ec081da5ec1ecc24640
  bbox:
  - -122.683781
  - 45.5227939
  - -122.6836411
  - 45.5228529
  index_anchor_offset_m: 4.64
---

# 89000200 — Flatiron Building

1223--1225 SW Stark St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `9573005e-1515-400d-ade1-6cd774181d58`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000200.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000200 — Flatiron Building (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Flatiron Building 2-story+mezzanine Chicago School/Classical, white Roman stone, triangular 32ft sides 21ft base, 2 bays pilasters N/S, entablature dentil cornice, undulating parapet medallions, flat roof, bay windows upper; photos west/north

Model: bespoke `pipeline/manual/89000200.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 48 m2, GERS `9573005e-1515-400d-ade1-6cd774181d58`).
Eave 8.2 m, total 9.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
parapet/cornice too subtle; strengthened bands. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/89000200.py`; packet `models/oregon/by-gers/9573005e-1515-400d-ade1-6cd774181d58/model.gltf` +
`metadata.json` (51203 bytes, sha256 7e8527c9e4c3…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/89000200-Text.pdf), nomination photos viewed (89000200-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth to west point/SW corner; protruding 2-story bay box removed (upper convex bay windows are in facade plane), parapet/entablature band strengthened.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
