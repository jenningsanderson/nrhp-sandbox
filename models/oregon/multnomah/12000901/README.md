---
nrhp_ref: '12000901'
nrhp_refs_all:
- '12000901'
name: Sengstake Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 310 NW Broadway
gers_id: 5d1de850-70dd-4e50-8cfd-3c78a405e748
status: finished
publishable: true
held_reason: null
lon: -122.6773051
lat: 45.5254107
eave_height_m: 11.0
total_height_m: 11.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000901.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000901.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000901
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
source_script: pipeline/manual/12000901.py
model_file: models/oregon/multnomah/models-by-gers/5d1de850-70dd-4e50-8cfd-3c78a405e748.gltf
index: models/oregon/multnomah/index.yaml
---

# 12000901 — Sengstake Building

310 NW Broadway, Portland, Multnomah County, Oregon.

Status **finished**. GERS `5d1de850-70dd-4e50-8cfd-3c78a405e748`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000901.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W
- Photos PDF not digitized (PNG placeholder); embedded photos in nomination Text PDF viewed

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**12000901 — Sengstake Building (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1914 Sengstake 3-story+basement red-brick two-part commercial block 100x40ft, 8 bays west/3 south, cast-stone Tudor trim/spandrels, sheet-metal belt course+cornice, storefronts 5 west/2 south plate glass+transoms; embedded photo west/south

Model: bespoke `pipeline/manual/12000901.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 408 m2, GERS `5d1de850-70dd-4e50-8cfd-3c78a405e748`).
Eave 11.0 m, total 11.7 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
belt course/cornice too subtle; strengthened bands and storefront. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/12000901.py`; packet `models/oregon/by-gers/5d1de850-70dd-4e50-8cfd-3c78a405e748/model.gltf` +
`metadata.json` (176778 bytes, sha256 650b4185679c…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/12000901-Text.pdf), embedded exterior photos in Text PDF viewed (Photos PDF placeholder), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth west/south corner; upper Tudor-arch bay windows widened, storefront awning/sign band added per embedded photos.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
