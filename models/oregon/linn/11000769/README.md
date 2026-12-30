---
nrhp_ref: '11000769'
nrhp_refs_all:
- '11000769'
name: Andrus, Jerry, House
state: oregon
county: Linn
county_slug: linn
city: Albany
address: 1638 1st Ave E.
gers_id: 0b640e0d-eec8-49ee-8cd5-56892104f963
status: finished
publishable: true
held_reason: null
lon: -123.099309475
lat: 44.63784735
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000769.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000769.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000769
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
source_script: pipeline/manual/11000769.py
model_file: models/oregon/linn/models-by-gers/0b640e0d-eec8-49ee-8cd5-56892104f963.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -123.099309475
  lat: 44.63784735
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000080000007250c24c5bc65ec0eec04a4fa2514640c1690b1959c65ec012c53fc7a251464031957ec259c65ec0d923d40ca951464030babc395cc65ec03fa7c585a8514640367a90f95bc65ec0bd169925a6514640e93b09b65bc65ec09fcfdb33a6514640848da1525bc65ec00c642c89a25146407250c24c5bc65ec0eec04a4fa2514640
  bbox:
  - -123.099379
  - 44.6377658
  - -123.0991881
  - 44.6379715
  index_anchor_offset_m: 3.74
---

# 11000769 — Andrus, Jerry, House

1638 1st Ave E., Albany, Linn County, Oregon.

Status **finished**. GERS `0b640e0d-eec8-49ee-8cd5-56892104f963`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000769.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**11000769 — Andrus, Jerry, House (Albany)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Photos embedded in Text PDF (Photos PDF is stub).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1893 Late-Victorian Stick/Eastlake stucco-over-brick 1.5st, steep multiple gable+hip roof, veranda turned posts, keyhole/Moorish windows N+E facades, 1/1 sash, spool/spindle Eastlake ornament; photo N front keyhole window + sunburst gable

Model: bespoke `pipeline/manual/11000769.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 242 m2, GERS `0b640e0d-eec8-49ee-8cd5-56892104f963`).
Eave 4.6 m, total 8.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
ridge chimney absent in render1 vs photo roofline; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/11000769.py`; packet `models/oregon/by-gers/0b640e0d-eec8-49ee-8cd5-56892104f963/model.gltf` +
`metadata.json` (123375 bytes, sha256 685c43714011…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/11000769-Text.pdf), embedded exterior photos in Text PDF viewed (Photos PDF is stub), render2 compared, render3 saved.
Largest discrepancy fix: north porch narrowed/offset to documented 6x11ft NE cross-gable porch (render2 full-width slab), keyhole arch reduced to Sec7 46in scale, front gable widened. Regenerated bespoke script (no procedural generator), render3 saved: render3.
