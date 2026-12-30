---
nrhp_ref: '92000064'
nrhp_refs_all:
- '92000064'
name: Bexell, John, House
state: oregon
county: Benton
county_slug: benton
city: Corvallis
address: 3009 NW. Van Buren Ave.
gers_id: 40905229-df32-43c3-80bb-3e9f4f47f07e
status: finished
publishable: true
held_reason: null
lon: -123.28496270833334
lat: 44.5709104
eave_height_m: 3.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000064.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000064.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/92000064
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
source_script: pipeline/manual/92000064.py
model_file: models/oregon/benton/models-by-gers/40905229-df32-43c3-80bb-3e9f4f47f07e.gltf
index: models/oregon/benton/index.yaml
anchor:
  lon: -123.28496270833334
  lat: 44.5709104
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000c00000063a93f0c3ed25ec0fc2ce0af13494640937593733dd25ec0fc2ce0af13494640c91528733dd25ec0c77b7a1112494640ffcf61be3cd25ec05c3b511212494640ffcf61be3cd25ec0eb7f6f89124946407db262b83ad25ec07f3f468a124946404712ceb83ad25ec0a8b8bb1814494640054eb6813bd25ec013f9e41714494640054eb6813bd25ec06cc8e47915494640fe0e45813ed25ec0d7080e791549464033afd9803ed25ec0fc2ce0af1349464063a93f0c3ed25ec0fc2ce0af13494640
  bbox:
  - -123.285065
  - 44.5708639
  - -123.284834
  - 44.5709679
  index_anchor_offset_m: 1.45
---

# 92000064 — Bexell, John, House

3009 NW. Van Buren Ave., Corvallis, Benton County, Oregon.

Status **finished**. GERS `40905229-df32-43c3-80bb-3e9f4f47f07e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/92000064.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Catslide eave curve not modelled; dormer system simplified
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**92000064 — Bexell, John, House (Corvallis)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/92000064-Text.pdf`, `92000064-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Tudor Revival Norman Farmhouse single-story block very steep 16/12 gable roof N-S ridge, comb-sawn cedar shingles (paint changed light green to dark red), stucco+false half-timbering gable ends/dormers, complex wall dormers each slope, large central combed-brick chimney, shed wing east; photos steep front gable half-timbered, arched entry

Model: bespoke `pipeline/manual/92000064.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 150 m2, GERS `40905229-df32-43c3-80bb-3e9f4f47f07e`).
Eave 3.2 m, total 8.2 m, roof `gable_perp`, floors/opening rows 1,
front azimuth ~0deg. Features written in script: halftimber, dormer2, chimney1, porch.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Catslide eave curve not modelled; dormer system simplified. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/92000064.py`; packet `models/oregon/by-gers/40905229-df32-43c3-80bb-3e9f4f47f07e/model.gltf` +
`metadata.json` (84665 bytes, sha256 6681e396c99b…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/92000064-Text.pdf`), nomination photos viewed (`92000064-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: no front porch in Sec7/photo (arched entry in steep gable); porch removed, arched entry and large central combed-brick chimney added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
