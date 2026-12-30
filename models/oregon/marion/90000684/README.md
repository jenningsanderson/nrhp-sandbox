---
nrhp_ref: '90000684'
nrhp_refs_all:
- '90000684'
name: Livesley, T. A., House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 533 Lincoln St., S.
gers_id: dc93a57b-9db8-4e51-896b-b6b454f49d0d
status: finished
publishable: true
held_reason: null
lon: -123.0507465
lat: 44.9257009
eave_height_m: 7.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000684.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000684.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000684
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
source_script: pipeline/manual/90000684.py
model_file: models/oregon/marion/models-by-gers/dc93a57b-9db8-4e51-896b-b6b454f49d0d.gltf
index: models/oregon/marion/index.yaml
---

# 90000684 — Livesley, T. A., House

533 Lincoln St., S., Salem, Marion County, Oregon.

Status **finished**. GERS `dc93a57b-9db8-4e51-896b-b6b454f49d0d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/90000684.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Irregular U-plan blocks simplified to footprint walls + single hip mass; half-timber pattern schematic
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**90000684 — Livesley, T. A., House (Salem)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/90000684-Text.pdf`, `90000684-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Nomination Sec7: Tudor 2.5st+daylight basement, light-tan stucco + brown half-timbering, high hipped wood-shingle roofs with hipped dormers, multipane casements, U-shaped front facing south, jetty/belt course; photo historic view shows half-timbered upper story, steep hip roofs, dormers

Model: bespoke `pipeline/manual/90000684.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 424 m2, GERS `dc93a57b-9db8-4e51-896b-b6b454f49d0d`).
Eave 7.6 m, total 11.0 m, roof `hip`, floors/opening rows 3,
front azimuth ~180deg. Features written in script: halftimber, dormer4, chimney2, bay.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was the bounding-box roof prism overhanging the irregular footprint (and, where
applicable, front-edge/render-azimuth choice). Render2 after fix:
footprint-following roof, front/render azimuth corrected (Boon/Parkview front
edge override where length-weighted choice picked the wrong facade).
Renders: render1,
render2.

Gaps: Irregular U-plan blocks simplified to footprint walls + single hip mass; half-timber pattern schematic. Fine ornament (brackets, cresting, patterned
shingles/brick, signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/90000684.py`; packet `models/oregon/by-gers/dc93a57b-9db8-4e51-896b-b6b454f49d0d/model.gltf` +
`metadata.json` (305946 bytes, sha256 f70862382dc2…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/90000684-Text.pdf`), nomination photos viewed (`90000684-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: oval breakfast-room tower with conical roof (Sec7/photo) was missing; added tower on south front, render azimuth corrected to front elevation. Regenerated bespoke script (no procedural generator), render3 saved: render3.
