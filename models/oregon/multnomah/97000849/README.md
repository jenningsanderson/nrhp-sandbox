---
nrhp_ref: '97000849'
nrhp_refs_all:
- '97000849'
name: Dickson, Henry B., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2123 NE Twenty-First Ave.
gers_id: cf0ab485-85a1-41ff-b5b6-4a6ffe57c538
status: finished
publishable: true
held_reason: null
lon: -122.64460164285715
lat: 45.5378423
eave_height_m: 6.8
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/97000849.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/97000849.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/97000849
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
source_script: pipeline/manual/97000849.py
model_file: models/oregon/multnomah/models-by-gers/cf0ab485-85a1-41ff-b5b6-4a6ffe57c538.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64460164285715
  lat: 45.5378423
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000002771b1fd3fa95ec039d4efc2d6c44640a4eeb90240a95ec0792dd791d9c446408bee6a0341a95ec0262f7c8ed9c44640970f520141a95ec097040363d8c446400d0c6a0943a95ec05c48765bd8c44640846d7a0643a95ec03fd9deb8d6c446402771b1fd3fa95ec039d4efc2d6c44640
  bbox:
  - -122.6447166
  - 45.5378028
  - -122.6445307
  - 45.5378897
  index_anchor_offset_m: 2.31
---

# 97000849 — Dickson, Henry B., House

2123 NE Twenty-First Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `cf0ab485-85a1-41ff-b5b6-4a6ffe57c538`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/97000849.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Stucco/shingle storey split schematic band
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**97000849 — Dickson, Henry B., House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/97000849-Text.pdf`, `97000849-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: eclectic Arts&Crafts/Colonial Revival 2.5st faces north, steep gable roof classical cornice close verges, roughcast stucco ground/painted wood shingles upper flared over belt cornice, gabled wall dormer asymmetric street facade, veranda shed roof clustered piers/columns flat deck balustrade, pedimented Tuscan portico Adamesque fanlight, large brick end chimney; photos north facade veranda above street garage

Model: bespoke `pipeline/manual/97000849.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 99 m2, GERS `cf0ab485-85a1-41ff-b5b6-4a6ffe57c538`).
Eave 6.8 m, total 11.0 m, roof `gable_par`, floors/opening rows 2,
front azimuth ~0deg. Features written in script: porch, dormer1, chimney1, band, pediment.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Stucco/shingle storey split schematic band. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/97000849.py`; packet `models/oregon/by-gers/cf0ab485-85a1-41ff-b5b6-4a6ffe57c538/model.gltf` +
`metadata.json` (96241 bytes, sha256 e607b5616733…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/97000849-Text.pdf`), nomination photos viewed (`97000849-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: pediment was at eave height; Sec7/photo portico is a low pedimented hood and veranda has flat deck with balustrade - eave pediment removed, veranda deck/balustrade and gabled wall dormer added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
