---
nrhp_ref: '82003731'
nrhp_refs_all:
- '82003731'
name: Ax Billy Department Store
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: E. 10th Ave. and Willamette St.
gers_id: 6539530b-dba1-4622-b1e1-403349471c62
status: finished
publishable: true
held_reason: null
lon: -123.09225966
lat: 44.04903436
eave_height_m: 9.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003731.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003731.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003731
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
source_script: pipeline/manual/82003731.py
model_file: models/oregon/lane/models-by-gers/6539530b-dba1-4622-b1e1-403349471c62.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.09225966
  lat: 44.04903436
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000001ad58e87e3c55ec00a7ec0a8490646406fc8f5a5edc55ec00479d1b249064640c2c650a9edc55ec0d89c8367420646406ed3e98ae3c55ec07361495e420646401ad58e87e3c55ec00a7ec0a849064640
  bbox:
  - -123.0926307
  - 44.0489004
  - -123.0920123
  - 44.0491241
  index_anchor_offset_m: 5.52
---

# 82003731 — Ax Billy Department Store

E. 10th Ave. and Willamette St., Eugene, Lane County, Oregon.

Status **finished**. GERS `6539530b-dba1-4622-b1e1-403349471c62`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003731.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003731 — Ax Billy Department Store (Eugene)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1910 Ax Billy department store 2-story+mezzanine cream-white terra cotta brick Commercial Style, 80ft Willamette/160ft E10th, 4 bays display+entrance, Chicago windows 2nd, corbeled entablature dentil frieze, central parapet crests both facades; photos corner

Model: bespoke `pipeline/manual/82003731.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 1223 m2, GERS `6539530b-dba1-4622-b1e1-403349471c62`).
Eave 9.2 m, total 10.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
parapet crest/storefront too subtle; enlarged crest and glazing. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/82003731.py`; packet `models/oregon/by-gers/6539530b-dba1-4622-b1e1-403349471c62/model.gltf` +
`metadata.json` (200440 bytes, sha256 2df45f2e65d2…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/82003731-Text.pdf), nomination photos viewed (82003731-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth to SW Willamette/10th corner; Chicago windows and display storefront panels enlarged to photo scale, parapet crest retained.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
