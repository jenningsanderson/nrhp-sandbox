---
nrhp_ref: '12000079'
nrhp_refs_all:
- '12000079'
name: Oregon State Soldier's Home Hospital
state: oregon
county: Douglas
county_slug: douglas
city: Roseburg
address: 1624 W. Harvard Ave.
gers_id: 75d04cb3-2a69-4bf8-918d-267753814935
status: finished
publishable: true
held_reason: null
lon: -123.36768265555556
lat: 43.213872655555555
eave_height_m: 5.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/12000079.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/12000079.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/12000079
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable
    independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/12000079.py
model_file: models/oregon/douglas/models-by-gers/75d04cb3-2a69-4bf8-918d-267753814935.gltf
index: models/oregon/douglas/index.yaml
anchor:
  lon: -123.36768265555556
  lat: 43.213872655555555
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000090000001307753689d75ec0bd4e8f12609b4540bee204018dd75ec005ed1f555e9b454018a4cffd8bd75ec0cc84baa35a9b454028a4eb7882d75ec08869dfdc5f9b4540cfe2207c83d75ec074d8d880639b4540204839f386d75ec0b0e2546b619b4540562de92887d75ec0f1e54f65629b4540197f918689d75ec016f07c50619b45401307753689d75ec0bd4e8f12609b4540
  bbox:
  - -123.3679812
  - 43.2137036
  - -123.3673384
  - 43.2139741
  index_anchor_offset_m: 4.44
---

# 12000079 — Oregon State Soldier's Home Hospital

1624 W. Harvard Ave., Roseburg, Douglas County, Oregon.

Status **finished**. GERS `75d04cb3-2a69-4bf8-918d-267753814935`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/12000079.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**12000079 — Oregon State Soldier's Home Hospital (Roseburg)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Photos embedded in Text PDF (Photos PDF is stub).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1917 Soldiers Home Hospital Colonial Revival brick elongated, central projecting 2st gable portico six colossal Ionic columns bullseye tympanum, 1st identical wings round-arch windows keystones entablature hip roof, perpendicular end wings Palladian+bullseye gables; historic photo long brick hospital

Model: bespoke `pipeline/manual/12000079.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 697 m2, GERS `75d04cb3-2a69-4bf8-918d-267753814935`).
Eave 5.6 m, total 8.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
brick chimney over west wing; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/12000079.py`; packet `models/oregon/by-gers/75d04cb3-2a69-4bf8-918d-267753814935/model.gltf` +
`metadata.json` (193035 bytes, sha256 4286442fa1fd…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/12000079-Text.pdf), embedded exterior photos in Text PDF viewed (Photos PDF is stub), render2 compared, render3 saved.
Largest discrepancy fix: central two-storey portico raised/widened pediment, end-wing gables added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
