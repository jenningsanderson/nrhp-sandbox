---
nrhp_ref: '74001705'
nrhp_refs_all:
- '74001705'
name: Vista House
state: oregon
county: Multnomah
county_slug: multnomah
city: Crown Point
address: Columbia River Scenic Hwy.
gers_id: 784242e2-2d87-4ad6-8359-e86cb176c35b
status: finished
publishable: true
held_reason: null
lon: -122.24437461111113
lat: 45.53957431111111
eave_height_m: 10.6
total_height_m: 16.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001705.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001705.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001705
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/74001705.py
model_file: models/oregon/multnomah/models-by-gers/784242e2-2d87-4ad6-8359-e86cb176c35b.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.24437461111113
  lat: 45.53957431111111
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000127d8857a38f5ec002f04fa912c546400bff3394a48f5ec0a3b9049612c546408274b169a58f5ec0e5dcdc4e11c546406a1bda5ba58f5ec0ecb9f1930fc54640ca0fa672a48f5ec05e8f78680ec546409bed6536a38f5ec0bdc5c37b0ec546405a187d60a28f5ec07ba2ebc20fc546407171546ea28f5ec074c5d67d11c54640127d8857a38f5ec002f04fa912c54640
  bbox:
  - -122.244471
  - 45.5395022
  - -122.2442857
  - 45.539632
  index_anchor_offset_m: 0.85
---

# 74001705 — Vista House

Columbia River Scenic Hwy., Crown Point, Multnomah County, Oregon.

Status **finished**. GERS `784242e2-2d87-4ad6-8359-e86cb176c35b`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001705.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001705 — Vista House (Crown Point)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1916 Vista House octagonal reinforced concrete 44ft diameter 55ft height on 64ft substructure, light gray sandstone facing, marble/Kasota trim, green glazed tile dome roof, arched openings; photos aerial/front

Model: bespoke `pipeline/manual/74001705.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 167 m2, GERS `784242e2-2d87-4ad6-8359-e86cb176c35b`).
Eave 9.0 m, total 14.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
dome too low vs 55ft height; raised dome. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/74001705.py`; packet `models/oregon/by-gers/784242e2-2d87-4ad6-8359-e86cb176c35b/model.gltf` +
`metadata.json` (98094 bytes, sha256 41fdd31be8f1…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/74001705-Text.pdf), nomination photos viewed (74001705-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth to south front; height corrected to documented 55ft (total 14.2->16.8m) with drum under green tile dome, arched entry reduced.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
