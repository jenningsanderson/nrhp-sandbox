---
nrhp_ref: '75001590'
nrhp_refs_all:
- '75001590'
name: Boon Brick Store
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 888 Liberty St., NE
gers_id: 04734890-d700-4c2e-945a-d58aceb849ea
status: finished
publishable: true
held_reason: null
lon: -123.03335004
lat: 44.948186379999996
eave_height_m: 7.0
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/75001590.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/75001590.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/75001590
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
source_script: pipeline/manual/75001590.py
model_file: models/oregon/marion/models-by-gers/04734890-d700-4c2e-945a-d58aceb849ea.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.03335004
  lat: 44.948186379999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000d0cf793224c25ec0abb58bc45f794640a2293bfd20c25ec09671f8495a794640a28b97b81fc25ec08a33d0c65b7946409b9141ee22c25ec09f77634161794640d0cf793224c25ec0abb58bc45f794640
  bbox:
  - -123.0334593
  - 44.9480679
  - -123.0331861
  - 44.9482805
  index_anchor_offset_m: 2.54
---

# 75001590 — Boon Brick Store

888 Liberty St., NE, Salem, Marion County, Oregon.

Status **finished**. GERS `04734890-d700-4c2e-945a-d58aceb849ea`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/75001590.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Iron shutters/plaster ornament schematic; side walls get inferred windows contrary to blank - noted
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**75001590 — Boon Brick Store (Salem)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/75001590-Text.pdf`, `75001590-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: 2st brick store 25x80ft, long blank tapered side walls, squat west storefront vernacular Italianate plastered delicate moldings/brackets, upper double 3-light casements heavy cast iron shutters, east back 3 casements, north wall mostly blind; photos west Italianate front storefront + historic side

Model: bespoke `pipeline/manual/75001590.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 191 m2, GERS `04734890-d700-4c2e-945a-d58aceb849ea`).
Eave 7.0 m, total 7.6 m, roof `flat`, floors/opening rows 2,
front azimuth ~321deg. Features written in script: band.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Iron shutters/plaster ornament schematic; side walls get inferred windows contrary to blank - noted. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/75001590.py`; packet `models/oregon/by-gers/04734890-d700-4c2e-945a-d58aceb849ea/model.gltf` +
`metadata.json` (122020 bytes, sha256 d063416c83ec…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/75001590-Text.pdf`), nomination photos viewed (`75001590-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: plastered Italianate front with delicate moldings/brackets and parapet to total height (Sec7/photo) added; long blank side walls retained. Regenerated bespoke script (no procedural generator), render3 saved: render3.
