---
nrhp_ref: '00001022'
nrhp_refs_all:
- '00001022'
name: Tichner, Abraham, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 114 SW Kingston Ave.
gers_id: 7d5af25d-a027-498f-8fde-77fdf95b75ba
status: finished
publishable: true
held_reason: null
lon: -122.7064194
lat: 45.52329108
eave_height_m: 7.0
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00001022.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00001022.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00001022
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
source_script: pipeline/manual/00001022.py
model_file: models/oregon/multnomah/models-by-gers/7d5af25d-a027-498f-8fde-77fdf95b75ba.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.7064194
  lat: 45.52329108
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000cd7bf72235ad5ec0c5a5cfb3fec246407f349c3237ad5ec0952133bcfec2464090717b3837ad5ec0c7df51befbc246405511137937ad5ec05b9f28bffbc2464049f02b7b37ad5ec0e5b67d8ffac24640f6acb54137ad5ec050f7a68efac2464049ab104537ad5ec0211d1ec2f8c24640eaa80fc935ad5ec0a49f15bdf8c246407f68e6c935ad5ec09fe2dd36f8c24640f18288d434ad5ec0b724ac32f8c2464009c556d034ad5ec0fdca3967fac24640bb86cf8c34ad5ec0680b6366fac246406888748934ad5ec0209be447fcc246408099942735ad5ec0ded9684afcc24640cd7bf72235ad5ec0c5a5cfb3fec24640
  bbox:
  - -122.7065113
  - 45.5231994
  - -122.7063316
  - 45.5233989
  index_anchor_offset_m: 0.24
---

# 00001022 — Tichner, Abraham, House

114 SW Kingston Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7d5af25d-a027-498f-8fde-77fdf95b75ba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00001022.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**00001022 — Tichner, Abraham, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1915 2.5-story Colonial Revival wood-frame rectangular, cedar shingle siding, low-pitched composition roof, modillioned cornice/entablature, central portico, projecting pedimented bay dormer 3 windows, porte-cochere Tuscan columns, 1931 north addition; photo west facade

Model: bespoke `pipeline/manual/00001022.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 241 m2, GERS `7d5af25d-a027-498f-8fde-77fdf95b75ba`).
Eave 7.0 m, total 9.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
portico/dormer underscaled; enlarged both. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/00001022.py`; packet `models/oregon/by-gers/7d5af25d-a027-498f-8fde-77fdf95b75ba/model.gltf` +
`metadata.json` (130710 bytes, sha256 f0816a135706…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/00001022-Text.pdf), nomination photos viewed (00001022-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: central portico raised to full-height documented portico and narrowed, projecting pedimented bay dormer placed above portico on west slope (two ridge dormers removed), undocumented front bay removed.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
