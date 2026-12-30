---
nrhp_ref: '76001581'
nrhp_refs_all:
- '76001581'
name: Snowy Butte Flour Mill
state: oregon
county: Jackson
county_slug: jackson
city: Eagle Point
address: Off OR 62
gers_id: d5958252-6a27-4294-86a8-ed28275f25f3
status: finished
publishable: true
held_reason: null
lon: -122.79823988888887
lat: 42.47415453333333
eave_height_m: 11.5
total_height_m: 15.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001581.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001581.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001581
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
source_script: pipeline/manual/76001581.py
model_file: models/oregon/jackson/models-by-gers/d5958252-6a27-4294-86a8-ed28275f25f3.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.79823988888887
  lat: 42.47415453333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000054837a4416b35ec0414c1d3faf3c4540617c879114b35ec034ac9800b23c4540b4a8f4b814b35ec0d4d17135b23c4540deb7109a13b35ec015e9d907b43c4540e3ca34f515b35ec090b6966eb73c45403a2f04ef1ab35ec0ca8b4cc0af3c4540f32c527218b35ec049b9a063ac3c45403c86c77e16b35ec0e8a4f78daf3c454054837a4416b35ec0414c1d3faf3c4540
  bbox:
  - -122.7985189
  - 42.4740109
  - -122.7980714
  - 42.4743479
  index_anchor_offset_m: 6.91
---

# 76001581 — Snowy Butte Flour Mill

Off OR 62, Eagle Point, Jackson County, Oregon.

Status **finished**. GERS `d5958252-6a27-4294-86a8-ed28275f25f3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/76001581.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**76001581 — Snowy Butte Flour Mill (Eagle Point)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1872 Snowy Butte/Butte Creek flour mill 4-story+daylight basement timber frame, vertical siding, steep gable roof, stone basement wall west, shed-roof loading dock front, later side additions/bins north; historic+1975 photos front/side

Model: bespoke `pipeline/manual/76001581.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 613 m2, GERS `d5958252-6a27-4294-86a8-ed28275f25f3`).
Eave 11.5 m, total 15.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
main mill mass too low; raised gable mass and dock shed. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/76001581.py`; packet `models/oregon/by-gers/d5958252-6a27-4294-86a8-ed28275f25f3/model.gltf` +
`metadata.json` (30803 bytes, sha256 3918b651fbfb…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/76001581-Text.pdf), nomination photos viewed (76001581-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth to west/NW mill front; weathered vertical siding darkened, dense 4x4 window grid reduced to sparse mill openings in photos, dock/doors retained.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
