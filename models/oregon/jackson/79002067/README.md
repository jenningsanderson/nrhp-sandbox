---
nrhp_ref: '79002067'
nrhp_refs_all:
- '79002067'
name: Woolen, Isaac, House
state: oregon
county: Jackson
county_slug: jackson
city: Ashland
address: 131 N. Main St.
gers_id: 156ff154-1fbc-4010-8e34-aa2331856d3b
status: finished
publishable: true
held_reason: null
lon: -122.71731208888887
lat: 42.199346033333335
eave_height_m: 4.6
total_height_m: 7.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002067.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002067.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002067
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
source_script: pipeline/manual/79002067.py
model_file: models/oregon/jackson/models-by-gers/156ff154-1fbc-4010-8e34-aa2331856d3b.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.71731208888887
  lat: 42.199346033333335
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000900000041f74086e9ad5ec0ede75e71821945401e9ac3ffe7ad5ec0874ac8ac8319454072f7de84e7ad5ec08eb1135e8219454013c7cbe4e5ad5ec0b1c975ae8319454019af7955e7ad5ec07315e698871945401e215e32e9ad5ec09895dc1786194540e80d9cd8e8ad5ec069cfc0238519454064294822eaad5ec087d4fe188419454041f74086e9ad5ec0ede75e7182194540
  bbox:
  - -122.7174154
  - 42.199291
  - -122.7171566
  - 42.1994506
  index_anchor_offset_m: 3.27
---

# 79002067 — Woolen, Isaac, House

131 N. Main St., Ashland, Jackson County, Oregon.

Status **finished**. GERS `156ff154-1fbc-4010-8e34-aa2331856d3b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002067.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Bracket ornament schematic; rear addition in footprint
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002067 — Woolen, Isaac, House (Ashland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/79002067-Text.pdf`, `79002067-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination: Italianate 1.5st L-shaped wood frame 8in channel siding ~46ft front x33ft + rear addition, three primary gables pitched roof boxed cornices large brackets panelled frieze, projecting bays east(front)+south segmental-arch sash, entry porch in L corner, balcony above; photos east/south elevations bays+porch+balcony

Model: bespoke `pipeline/manual/79002067.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 202 m2, GERS `156ff154-1fbc-4010-8e34-aa2331856d3b`).
Eave 4.6 m, total 7.4 m, roof `gable_perp`, floors/opening rows 2,
front azimuth ~90deg. Features written in script: porch, bay, balcony, chimney2.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Bracket ornament schematic; rear addition in footprint. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/79002067.py`; packet `models/oregon/by-gers/156ff154-1fbc-4010-8e34-aa2331856d3b/model.gltf` +
`metadata.json` (130907 bytes, sha256 d62210611dcd…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/79002067-Text.pdf`), nomination photos viewed (`79002067-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: balcony is above the east bay only (Sec7/photo), not three balconies across front; replaced with single bay balcony. Regenerated bespoke script (no procedural generator), render3 saved: render3.
