---
nrhp_ref: '93000922'
nrhp_refs_all:
- '93000922'
name: Pelton, John and Charlotte, House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 228 B St.
gers_id: 4e40b577-ccea-4368-a180-86207f5e1822
status: finished
publishable: true
held_reason: null
lon: -122.71137947777778
lat: 42.197589122222226
eave_height_m: 6.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000922.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000922.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000922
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
source_script: pipeline/manual/93000922.py
model_file: models/oregon/jackson/models-by-gers/4e40b577-ccea-4368-a180-86207f5e1822.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71137947777778
  lat: 42.197589122222226
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000850daa6887ad5ec0e53f49264c194540f6aee6a587ad5ec0c85ae8ef4a19454014aeec2788ad5ec0bc7e1c284b1945407f8f55a588ad5ec0767c6aab481945403e4adbae86ad5ec0e1a826d247194540d368723186ad5ec027abd84e4a194540861046a286ad5ec0e012807f4a194540156f096586ad5ec092b7b7b64b194540850daa6887ad5ec0e53f49264c194540
  bbox:
  - -122.7114652
  - 42.1975043
  - -122.7113155
  - 42.1976364
  index_anchor_offset_m: 3.86
---

# 93000922 — Pelton, John and Charlotte, House

228 B St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `4e40b577-ccea-4368-a180-86207f5e1822`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000922.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Rental house not in footprint/model
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000922 — Pelton, John and Charlotte, House (Ashland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/93000922-Text.pdf`, `93000922-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Stick/Eastlake 2st weatherboard ~50x40ft irregular projecting front wing, steeply pitched intercepting gables clipped ends, 1st projecting bay front wing three windows, shed-roof entry porch NW corner, stickwork paneling cutouts sunbursts lattice, sandstone foundation, separate rental house south; photos north facade bay porch lattice gable fire-damaged

Model: bespoke `pipeline/manual/93000922.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 113 m2, GERS `4e40b577-ccea-4368-a180-86207f5e1822`).
Eave 6.4 m, total 9.4 m, roof `gable_perp`, floors/opening rows 2,
front azimuth ~0deg. Features written in script: porch, bay, band.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Rental house not in footprint/model. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/93000922.py`; packet `models/oregon/by-gers/4e40b577-ccea-4368-a180-86207f5e1822/model.gltf` +
`metadata.json` (88934 bytes, sha256 71ac331e7b50…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/93000922-Text.pdf`), nomination photos viewed (`93000922-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: two interior brick chimneys were missing and stickwork/lattice gable paneling absent (Sec7/photo); chimneys and stickwork band added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
