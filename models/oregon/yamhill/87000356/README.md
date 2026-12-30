---
nrhp_ref: '87000356'
nrhp_refs_all:
- '87000356'
name: Foster Oil Company
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 216 Ferry St.
gers_id: 353a4055-7be5-4c5b-9273-c835da84869d
status: finished
publishable: true
held_reason: null
lon: -123.07497608571428
lat: 45.22089245714285
eave_height_m: 3.8
total_height_m: 4.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000356.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000356.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000356
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: garage door added, porte-cochere retained, azimuth to
    office front'
sculpt: sculpt.py
source_script: pipeline/manual/87000356.py
model_file: models/oregon/yamhill/models-by-gers/353a4055-7be5-4c5b-9273-c835da84869d.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.07497608571428
  lat: 45.22089245714285
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-clackamas-lane-yamhill/phase1.json
  footprint_wkb_hex: 01030000000100000007000000f7c14362ccc45ec06bda20ee459c464027497c93cbc45ec03657cd73449c4640b64eb747cac45ec0362383dc459c46404a928c41ccc45ec0e6d5ef78499c464055aa9f92cec45ec0f9d687f5469c464091df9167cdc45ec0e9e797d2449c4640f7c14362ccc45ec06bda20ee459c4640
  bbox:
  - -123.0751082
  - 45.220839
  - -123.0748462
  - 45.2209922
  index_anchor_offset_m: 6.8
---

# 87000356 — Foster Oil Company

216 Ferry St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `353a4055-7be5-4c5b-9273-c835da84869d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000356.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: garage door added, porte-cochere retained, azimuth to office front

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000356 — Foster Oil Company (Dayton)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1-story Foster Oil tile-brick/brick/stucco, irregular office 18x18ft + garage 54x24ft, flat corrugated aluminium roof, stucco bands, fixed 4/6-light windows, porte-cochere 2 brick piers, sliding garage door; photo SW

Model: bespoke `pipeline/manual/87000356.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 178 m2, GERS `353a4055-7be5-4c5b-9273-c835da84869d`).
Eave 3.8 m, total/ridge 4.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
band2(b,3.0,3.5,'trim',0.14). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/87000356.py`; packet `models/oregon/by-gers/353a4055-7be5-4c5b-9273-c835da84869d/model.gltf` +
`metadata.json` (62412 bytes, sha256 8dff3428f64c…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: garage door added, porte-cochere retained, azimuth to office front.

Render3: render3. Verdict: publishable.
