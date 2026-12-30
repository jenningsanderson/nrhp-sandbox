---
nrhp_ref: '74001699'
nrhp_refs_all:
- '74001699'
name: Conser, Jacob, House
state: oregon
county: Marion
county_slug: marion
city: Jefferson
address: 114 Main St.
gers_id: 128ba6e0-fc41-409c-8a06-f0f17421859d
status: finished
publishable: true
held_reason: null
lon: -123.01258515555554
lat: 44.71970858888889
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001699.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001699.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001699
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
source_script: pipeline/manual/74001699.py
model_file: models/oregon/marion/models-by-gers/128ba6e0-fc41-409c-8a06-f0f17421859d.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.01258515555554
  lat: 44.71970858888889
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000c754b07cccc05ec0cb8ba779225c4640f587c157cfc05ec04e0e9f74225c4640d729fb53cfc05ec0bbbc94151e5c464018ffe329d0c05ec026fdbd141e5c46405ac05f27d0c05ec03a741f251b5c464061a010a6cdc05ec0223251291b5c464014beadaacdc05ec0ef535568205c4640d375977accc05ec019d3026a205c4640c754b07cccc05ec0cb8ba779225c4640
  bbox:
  - -123.0127053
  - 44.7195784
  - -123.0124804
  - 44.7198021
  index_anchor_offset_m: 1.56
---

# 74001699 — Conser, Jacob, House

114 Main St., Jefferson, Marion County, Oregon.

Status **finished**. GERS `128ba6e0-fc41-409c-8a06-f0f17421859d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001699.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001699 — Conser, Jacob, House (Jefferson)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1854 Conser House 1.5-story gable L-plan c.55x55ft wings 34ft wide, shiplap, 1.5-story portico 29x7ft fluted columns, 6/6 sash 1st 3/3 upper opening to portico, boxed cornice returns corner pilasters; photos front/side

Model: bespoke `pipeline/manual/74001699.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 280 m2, GERS `128ba6e0-fc41-409c-8a06-f0f17421859d`).
Eave 4.6 m, total 7.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
portico underscaled; enlarged porch. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/74001699.py`; packet `models/oregon/by-gers/128ba6e0-fc41-409c-8a06-f0f17421859d/model.gltf` +
`metadata.json` (147361 bytes, sha256 d6fb654a3531…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/74001699-Text.pdf), nomination photos viewed (74001699-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: front corrected west rear->east recessed portico facade; portico sized to documented 29x7ft 1.5-story with fluted columns, balcony band removed.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
