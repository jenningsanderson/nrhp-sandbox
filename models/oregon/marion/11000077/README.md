---
nrhp_ref: '11000077'
nrhp_refs_all:
- '11000077'
name: DeGuire, Murton E. and Lillian, House
state: oregon
county: Marion
county_slug: marion
city: Silverton
address: 631 B St
gers_id: 6bd3c341-8eba-46a7-a26c-c0bca9c3eae9
status: finished
publishable: true
held_reason: null
lon: -122.7793934
lat: 45.00985798
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000077
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/11000077.py
model_file: models/oregon/marion/models-by-gers/6bd3c341-8eba-46a7-a26c-c0bca9c3eae9.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -122.7793934
  lat: 45.00985798
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000003f13060ae1b15ec07fcd830541814640e0dcbaf6e0b15ec0e2523afd458146402786e464e2b15ec006cdf80846814640511c9b78e2b15ec00e886b10418146403f13060ae1b15ec07fcd830541814640
  bbox:
  - -122.7794477
  - 45.0097968
  - -122.7793557
  - 45.0099498
  index_anchor_offset_m: 1.8
---

# 11000077 — DeGuire, Murton E. and Lillian, House

631 B St, Silverton, Marion County, Oregon.

Status **finished**. GERS `6bd3c341-8eba-46a7-a26c-c0bca9c3eae9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000077.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**11000077 — DeGuire, Murton E. and Lillian, House (Silverton)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Photos embedded in Text PDF (Photos PDF is stub).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1906 Queen Anne/Colonial Revival 2.5st front-gabled flared bellcast eaves, opposing E/W wall dormers pedimented gables pent roofs, pedimented S entry porch Tuscan columns, square landing bay E canted bay W clipped SE corner 3-bay window, weatherboard+shingle gables granite foundation; photo side bay + dormer

Model: bespoke `pipeline/manual/11000077.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 116 m2, GERS `6bd3c341-8eba-46a7-a26c-c0bca9c3eae9`).
Eave 6.8 m, total 10.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
ridge chimney; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/11000077.py`; packet `models/oregon/by-gers/6bd3c341-8eba-46a7-a26c-c0bca9c3eae9/model.gltf` +
`metadata.json` (97054 bytes, sha256 d220cb98e935…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/11000077-Text.pdf), embedded exterior photos in Text PDF viewed (Photos PDF is stub), render2 compared, render3 saved.
Largest discrepancy fix: wall darkened to photo siding, south porch widened full-front, east landing bay glass reduced, stone foundation added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
