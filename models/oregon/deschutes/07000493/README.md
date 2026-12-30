---
nrhp_ref: 07000493
nrhp_refs_all:
- 07000493
name: Goodwillie--Allen House
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 875 NW Brooks St.
gers_id: 5b06d261-b94f-47e4-be25-a915f7bb4d97
status: finished
publishable: true
held_reason: null
lon: -121.31502498181818
lat: 44.059402354545455
eave_height_m: 3.8
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000493.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000493.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000493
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
source_script: pipeline/manual/07000493.py
model_file: models/oregon/deschutes/models-by-gers/5b06d261-b94f-47e4-be25-a915f7bb4d97.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.31502498181818
  lat: 44.059402354545455
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000021077f52a545ec093d629a09a0746400f0fbcb527545ec0cbb3dce396074640bc410f1027545ec02f5fa80d98074640bce24e8e27545ec0c4d6c79e98074640286b2ffd26545ec09494aaa399074640af7378ad29545ec068098dbb9c074640b5d48beb29545ec01581fb4b9c074640b58cd47b2a545ec033ae13f29c074640491bfd1e2b545ec04b8050cd9b074640b5bae69f2a545ec08d89833a9b074640021077f52a545ec093d629a09a074640
  bbox:
  - -121.3151319
  - 44.0592923
  - -121.3148797
  - 44.0594771
  index_anchor_offset_m: 2.29
---

# 07000493 — Goodwillie--Allen House

875 NW Brooks St., Bend, Deschutes County, Oregon.

Status **finished**. GERS `5b06d261-b94f-47e4-be25-a915f7bb4d97`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000493.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Pergola not modelled; stone piers schematic porch posts
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**07000493 — Goodwillie--Allen House (Bend)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/07000493-Text.pdf`, `07000493-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: early Craftsman Bungalow 1904 rectangular 1.5st low horizontal, cruciform large hipped dormers west(front)/north/south + shed dormer east, full-length west porch lava-rock piers/columns, south pergola tapered lava pillars, three stone chimneys, narrow eaves; photos west porch stone piers hip dormer

Model: bespoke `pipeline/manual/07000493.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 194 m2, GERS `5b06d261-b94f-47e4-be25-a915f7bb4d97`).
Eave 3.8 m, total 6.3 m, roof `hip`, floors/opening rows 1,
front azimuth ~270deg. Features written in script: porch, dormer1, chimney2.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Pergola not modelled; stone piers schematic porch posts. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/07000493.py`; packet `models/oregon/by-gers/5b06d261-b94f-47e4-be25-a915f7bb4d97/model.gltf` +
`metadata.json` (71452 bytes, sha256 3b3fc184bfec…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/07000493-Text.pdf`), nomination photos viewed (`07000493-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: front edge was a 5m NW end segment; full-length porch and large hipped dormer are on west (SW long) elevation (Sec7/photo) - front edge corrected to long SW edge, south pergola piers and third stone chimney added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
