---
nrhp_ref: '82003753'
nrhp_refs_all:
- '82003753'
name: Milarkey Building
state: oregon
county: Umatilla
county_slug: umatilla
city: Pendleton
address: 203 S. Main St.
gers_id: 0e58bf37-20b5-48a1-9085-204eaa6642af
status: finished
publishable: true
held_reason: null
lon: -118.78775175999999
lat: 45.67248602
eave_height_m: 7.8
total_height_m: 8.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003753.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003753.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003753
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/82003753.py
model_file: models/oregon/umatilla/models-by-gers/0e58bf37-20b5-48a1-9085-204eaa6642af.gltf
index: models/oregon/umatilla/index.yaml
anchor:
  lon: -118.78775175999999
  lat: 45.67248602
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000009b00c3f267b25dc0ccbcb09014d646406b4b789d68b25dc09bea24b616d646409e49f6636eb25dc01aea663513d64640039fd5b86db25dc0b6fc1b0f11d646409b00c3f267b25dc0ccbcb09014d64640
  bbox:
  - -118.7879877
  - 45.6723956
  - -118.7875945
  - 45.6725681
  index_anchor_offset_m: 3.09
---

# 82003753 — Milarkey Building

203 S. Main St., Pendleton, Umatilla County, Oregon.

Status **finished**. GERS `0e58bf37-20b5-48a1-9085-204eaa6642af`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003753.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Painted brick colour from B&W/text uncertain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003753 — Milarkey Building (Pendleton)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/82003753-Text.pdf`, `82003753-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: commercial Italianate 2st brick 26x100ft, Main St facade east-northeast 3 bays recessed entrance display storefront cast-iron columns, Court St side 7 upper windows, segmental-arch 1-over-1 sash corbelled string course, panelled parapet corbelled cap/dentil cornice, striped canvas awnings historic; photos in PDF include historic views

Model: bespoke `pipeline/manual/82003753.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 238 m2, GERS `0e58bf37-20b5-48a1-9085-204eaa6642af`).
Eave 7.8 m, total 8.3 m, roof `flat`, floors/opening rows 2,
front azimuth ~65deg. Features written in script: awning, band.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Painted brick colour from B&W/text uncertain. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/82003753.py`; packet `models/oregon/by-gers/0e58bf37-20b5-48a1-9085-204eaa6642af/model.gltf` +
`metadata.json` (215291 bytes, sha256 52fd0026ac78…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/82003753-Text.pdf`), nomination photos viewed (`82003753-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: panelled parapet raised to total height and Main-St storefront pilasters added; 3-bay front / 7-window Court side per Sec7. Regenerated bespoke script (no procedural generator), render3 saved: render3.
