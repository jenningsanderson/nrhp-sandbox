---
nrhp_ref: '00000445'
nrhp_refs_all:
- '00000445'
name: Cliff Lodge
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: 3345 Cascade Ave.
gers_id: f264e4bc-4085-45bb-b450-d076db49e3dd
status: finished
publishable: true
held_reason: null
lon: -121.54525228571428
lat: 45.70983914285715
eave_height_m: 5.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/00000445.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/00000445.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/00000445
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
source_script: pipeline/manual/00000445.py
model_file: models/oregon/hood_river/models-by-gers/f264e4bc-4085-45bb-b450-d076db49e3dd.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.54525228571428
  lat: 45.70983914285715
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000070000000262122ee4625ec048a30227dbda4640626a4b1de4625ec03b8db454deda464042cf66d5e7625ec04df8a57ededa4640e3c62de6e7625ec096404aecdada464032cc09dae4625ec025cd1fd3dada4640490ed8d5e4625ec0191f662fdbda46400262122ee4625ec048a30227dbda4640
  bbox:
  - -121.545404
  - 45.709803
  - -121.545173
  - 45.709915
  index_anchor_offset_m: 3.78
---

# 00000445 — Cliff Lodge

3345 Cascade Ave., Hood River, Hood River County, Oregon.

Status **finished**. GERS `f264e4bc-4085-45bb-b450-d076db49e3dd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/00000445.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**00000445 — Cliff Lodge (Hood River)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1928 Cliff Lodge Vernacular/Oregon Rustic Arts-Crafts, steep gable asymmetrical, large rock end chimney, multi-pane windows French doors, shingle siding, basalt foundation, bracketed shed porch stone front porch; photo distant gabled lodge in trees

Model: bespoke `pipeline/manual/00000445.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 209 m2, GERS `f264e4bc-4085-45bb-b450-d076db49e3dd`).
Eave 5.2 m, total 8.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
large rock end chimney mass; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/00000445.py`; packet `models/oregon/by-gers/f264e4bc-4085-45bb-b450-d076db49e3dd/model.gltf` +
`metadata.json` (109376 bytes, sha256 21947794f0d3…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/00000445-Text.pdf), nomination photos viewed (conflation/oregon/cache/00000445-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: shingle wall darkened, basalt foundation band raised, rock end chimney enlarged, porch narrowed. Regenerated bespoke script (no procedural generator), render3 saved: render3.
