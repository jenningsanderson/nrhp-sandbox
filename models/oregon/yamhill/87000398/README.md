---
nrhp_ref: '87000398'
nrhp_refs_all:
- '87000398'
name: Morse House
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 409 Oak St.
gers_id: e4119952-6e46-45b1-9b04-fb4edd4d4754
status: finished
publishable: true
held_reason: null
lon: -123.08008757142856
lat: 45.22211928571429
eave_height_m: 4.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/87000398.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/87000398.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/87000398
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
source_script: pipeline/manual/87000398.py
model_file: models/oregon/yamhill/models-by-gers/e4119952-6e46-45b1-9b04-fb4edd4d4754.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.08008757142856
  lat: 45.22211928571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000f5108dee20c55ec057b439ce6d9c4640a2d0b2ee1fc55ec0e1b721c66b9c4640c7f484251ec55ec0d4d51d8b6d9c4640734c16f71fc55ec02b85402e719c4640960854ff20c55ec0f086342a709c46403df19c2d20c55ec00fd4298f6e9c4640f5108dee20c55ec057b439ce6d9c4640
  bbox:
  - -123.080139
  - 45.222039
  - -123.079965
  - 45.222204
  index_anchor_offset_m: 3.17
---

# 87000398 — Morse House

409 Oak St., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `e4119952-6e46-45b1-9b04-fb4edd4d4754`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/87000398.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**87000398 — Morse House (Dayton)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: c1880 Morse Gothic Revival 1.5st T-plan 35x49ft shiplap medium gable boxed eaves, 4/4 sash pedimented cornices, small shed stoop brackets + second porch square post across recessed front, rear addition; photo gabled front porches

Model: bespoke `pipeline/manual/87000398.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 128 m2, GERS `e4119952-6e46-45b1-9b04-fb4edd4d4754`).
Eave 4.8 m, total 7.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
brick chimney; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/87000398.py`; packet `models/oregon/by-gers/e4119952-6e46-45b1-9b04-fb4edd4d4754/model.gltf` +
`metadata.json` (95590 bytes, sha256 ef0a846c0b00…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/87000398-Text.pdf), nomination photos viewed (conflation/oregon/cache/87000398-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: recessed-front porch narrowed/offset, bracketed stoop added, chimney seated on roof. Regenerated bespoke script (no procedural generator), render3 saved: render3.
