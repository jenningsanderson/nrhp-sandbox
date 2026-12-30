---
nrhp_ref: '81000351'
nrhp_refs_all:
- '81000351'
name: Pine Butte School
state: montana
county: Gallatin
county_slug: gallatin
city: Bozeman
address: W of Bozeman
gers_id: f06d2eb2-994d-4d7a-89f4-e798bc6a1bc6
status: finished
publishable: true
held_reason: null
lon: -111.24934089999999
lat: 45.67041282
eave_height_m: null
total_height_m: null
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000351.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000351.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000351
quality:
  verdict: unjudged-legacy (independent review recorded, no verdict)
  package_verdict: UNJUDGED
  judge_md: absent
  quality_note: 'Independent review recorded in judge_summary but no verdict or rubric scores; sculpting package verdict UNJUDGED (no JUDGE.md). Status field is separate.'
  held_reason: null
  iterations: 3
  confidence: batch2-threshold
  provisional: true
  footprint_mismatch: 'False'
  gaps_count: 3
  judge_summary: 'independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/81000351.py
model_file: models/montana/gallatin/models-by-gers/f06d2eb2-994d-4d7a-89f4-e798bc6a1bc6.gltf
index: models/montana/gallatin/index.yaml
anchor:
  lon: -111.24934089999999
  lat: 45.67041282
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/montana-review-queue.json
  footprint_wkb_hex: 01030000000100000005000000ffc5d8aef5cf5bc0427bf5f1d0d54640292e7d9ef5cf5bc0671591bcced54640d6bf907af4cf5bc0070d58cdced54640ad57ec8af4cf5bc04eb3e501d1d54640ffc5d8aef5cf5bc0427bf5f1d0d54640
  bbox:
  - -111.2493703
  - 45.6703716
  - -111.2492968
  - 45.6704409
  index_anchor_offset_m: 8.51
---

# 81000351 — Pine Butte School

W of Bozeman, Bozeman, Gallatin County, Montana.

Status **finished**. GERS `f06d2eb2-994d-4d7a-89f4-e798bc6a1bc6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000351.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- complex: frame shed (west) and two privies (south) are contributing but not the matched footprint, not modeled
- vestibule cap is pyramid approx of small gable
- footprint 5.4x7.5m is small for schoolhouse; taken as Overture truth

## Judge / review summary

independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000351 manual model review**

Photo #10 from east vs render az90: white 1st gable school, 5-window east band, north entry vestibule, chimney. Iter2 narrowed band windows so they read as band not merged glass. GAP: contributing shed+2 privies not matched footprint, unmodeled. Overture height 0.62m bogus, ignored.

Iterations: 3 (render1 -> render2, viewed vs nomination photos each time). Note: bowtie/hourglass window artifacts in PNG renders are the shared renderer's painter depth-sort on large wall triangles; glTF opening geometry is planar quads offset from wall.

### Independent review (2026-12-24, not sculptor) — verdict: FIXED

Read nomination text cache (`conflation/batch2/cache/81000351-Text.pdf`), viewed nomination photos via pdftoppm, viewed render2, script and metadata; compared footprint/roof/stories/bays/features/material; fixed largest discrepancies in `pipeline/manual/81000351.py`, reran, viewed render3 (render3), iterated once more where render3 showed a defect.

Footprint: No mismatch flag warranted on available evidence: 5.4x7.5m 1-story gable school, east band + north vestibule match photo; shed/privies are separate contributing resources.

Fixes: vestibule shrunk 2.2x1.8->1.7x1.35m (was blank block dominating north end); door moved onto vestibule face (was hidden on north wall behind vestibule); brick chimney colored (was white/invisible); ridge lowered 5.3->4.95m, east band windows taller/narrower.

Remaining: vestibule cap pyramid approx; shed+privies unmodeled; west window count inferred (1 remains after infill).

Metadata: `independentReview` in models/montana/by-gers/f06d2eb2-994d-4d7a-89f4-e798bc6a1bc6/metadata.json (held=false); model 17739 bytes, 86 triangles. Bowtie/painter artifacts in PNG are renderer depth-sort, not glTF geometry.
