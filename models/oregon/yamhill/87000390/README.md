---
nrhp_ref: '87000390'
nrhp_refs_all:
- '87000390'
name: Mellinger--Ponnay House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 102 Tribbett Court
gers_id: 9e496f42-3f81-4ad6-a475-9f50c9360fcf
status: finished
publishable: true
held_reason: null
lon: -123.06968219999999
lat: 45.2171522
eave_height_m: 6.4
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000390.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000390.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000390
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
source_script: pipeline/manual/87000390.py
model_file: models/oregon/yamhill/models-by-gers/9e496f42-3f81-4ad6-a475-9f50c9360fcf.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.06968219999999
  lat: 45.2171522
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000fa7e6abc74c45ec008e57d1ccd9b4640cf69166877c45ec062307f85cc9b4640ab93331477c45ec0e0b9f770c99b4640d6a8876874c45ec0876ef607ca9b4640fa7e6abc74c45ec008e57d1ccd9b4640
  bbox:
  - -123.069788
  - 45.217085
  - -123.069605
  - 45.217197
  index_anchor_offset_m: 1.67
---

# 87000390 — Mellinger--Ponnay House

102 Tribbett Court, Dayton, Yamhill County, Oregon.

Status **finished**. GERS `9e496f42-3f81-4ad6-a475-9f50c9360fcf`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000390.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000390 — Mellinger--Ponnay House (Dayton)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1891 Queen Anne T-plan 2st 46x24ft shiplap decorative shingle gables steep boxed-eave gable, 1/1 sash lambs-tongue caps diamond attic windows, 2st front bay gable roof, side shed porch chamfered posts rear hip porch, two corbelled ridge chimneys; photo front bay porches

Model: bespoke `pipeline/manual/87000390.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 137 m2, GERS `9e496f42-3f81-4ad6-a475-9f50c9360fcf`).
Eave 6.4 m, total 9.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
first corbelled ridge chimney (pair in Sec7); also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/87000390.py`; packet `models/oregon/by-gers/9e496f42-3f81-4ad6-a475-9f50c9360fcf/model.gltf` +
`metadata.json` (95295 bytes, sha256 8d3fd20cf99e…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/87000390-Text.pdf), nomination photos viewed (conflation/oregon/cache/87000390-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: two-storey bay glass slab split by storey, second ridge chimney added, wall whitened. Regenerated bespoke script (no procedural generator), render3 saved: render3.
