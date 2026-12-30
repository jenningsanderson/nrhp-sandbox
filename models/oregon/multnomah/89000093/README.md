---
nrhp_ref: '89000093'
nrhp_refs_all:
- '89000093'
name: Farrer, Franklin W., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2706 SE Yamhill
gers_id: 26e0add9-4ec4-4e89-8b5b-a3b8eca6bfd8
status: finished
publishable: true
held_reason: null
lon: -122.6379132
lat: 45.51552014
eave_height_m: 6.8
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/89000093.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/89000093.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/89000093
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
source_script: pipeline/manual/89000093.py
model_file: models/oregon/multnomah/models-by-gers/26e0add9-4ec4-4e89-8b5b-a3b8eca6bfd8.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.6379132
  lat: 45.51552014
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000006a786979d4a85ec03c66a032fec14640bd76c47cd4a85ec027eec220fac1464041199936d2a85ec0d3ef671dfac14640ee1a3e33d2a85ec054a86e2efec146406a786979d4a85ec03c66a032fec14640
  bbox:
  - -122.6379692
  - 45.5154454
  - -122.6378296
  - 45.51557
  index_anchor_offset_m: 1.75
---

# 89000093 — Farrer, Franklin W., House

2706 SE Yamhill, Portland, Multnomah County, Oregon.

Status **finished**. GERS `26e0add9-4ec4-4e89-8b5b-a3b8eca6bfd8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/89000093.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**89000093 — Farrer, Franklin W., House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Craftsman 2st rectangular intersecting gables, cast-stone first floor stucco second/gables, N front porch cast-stone supports diamond balustrade flat roof + uncovered upper porch balustrade pediment entry, cast-stone chimneys E+centre, rectangular side bays shed hoods; photo elevated porch + gables

Model: bespoke `pipeline/manual/89000093.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 150 m2, GERS `26e0add9-4ec4-4e89-8b5b-a3b8eca6bfd8`).
Eave 6.8 m, total 10.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
exposed east cast-stone chimney; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/89000093.py`; packet `models/oregon/by-gers/26e0add9-4ec4-4e89-8b5b-a3b8eca6bfd8/model.gltf` +
`metadata.json` (98173 bytes, sha256 b20275bb5871…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/89000093-Text.pdf), nomination photos viewed (conflation/oregon/cache/89000093-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: floating chimney moved onto roof, cast-stone first-floor band added, porch/upper-porch deck narrowed. Regenerated bespoke script (no procedural generator), render3 saved: render3.
