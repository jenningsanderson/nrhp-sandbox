---
nrhp_ref: '91000045'
nrhp_refs_all:
- '91000045'
name: Black, Dr. Walter, House
state: oregon
county: Clackamas
county_slug: clackamas
city: Lake Oswego
address: 1125 Maple St.
gers_id: 7ea34f70-4f21-4af1-a386-f75d4793af91
status: finished
publishable: true
held_reason: null
lon: -122.67202991818182
lat: 45.40983220909091
eave_height_m: 5.4
total_height_m: 9.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/91000045.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/91000045.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/91000045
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
source_script: pipeline/manual/91000045.py
model_file: models/oregon/clackamas/models-by-gers/7ea34f70-4f21-4af1-a386-f75d4793af91.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.67202991818182
  lat: 45.40983220909091
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b000000ecf593d604ab5ec00070ecd973b4464071427cbb00ab5ec00042dab573b446405f059db500ab5ec0114b6f2475b44640beae152301ab5ec0d089f32675b44640ff6f912001ab5ec01708a7aa75b44640b88f81e101ab5ec0294586b075b44640a652a2db01ab5ec0220c4d2377b446403a820afd02ab5ec01c075e2d77b44640b7ff120203ab5ec0766c04e275b4464086ba59cd04ab5ec0582547f075b44640ecf593d604ab5ec00070ecd973b44640
  bbox:
  - -122.6721703
  - 45.4097812
  - -122.6719183
  - 45.409887
  index_anchor_offset_m: 2.07
---

# 91000045 — Black, Dr. Walter, House

1125 Maple St., Lake Oswego, Clackamas County, Oregon.

Status **finished**. GERS `7ea34f70-4f21-4af1-a386-f75d4793af91`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/91000045.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**91000045 — Black, Dr. Walter, House (Lake Oswego)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1933 English Cottage/Arts-Crafts 2st lap siding+brick, steep intersecting wood-shingle gables, small gabled dormers N/S/W, shed porch rustic tooled posts S entrance, massive W endwall brick chimney + ridge chimney, multi-light casements groups; photo steep gables dormers

Model: bespoke `pipeline/manual/91000045.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 156 m2, GERS `7ea34f70-4f21-4af1-a386-f75d4793af91`).
Eave 5.4 m, total 9.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
massive west endwall chimney enlarged; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/91000045.py`; packet `models/oregon/by-gers/7ea34f70-4f21-4af1-a386-f75d4793af91/model.gltf` +
`metadata.json` (112466 bytes, sha256 4d5e31ad0692…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/91000045-Text.pdf), nomination photos viewed (conflation/oregon/cache/91000045-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: brick lower storey band added, west endwall chimney enlarged, documented ridge chimney added, porch reduced to shed-porch scale. Regenerated bespoke script (no procedural generator), render3 saved: render3.
