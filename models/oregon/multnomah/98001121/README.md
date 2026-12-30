---
nrhp_ref: '98001121'
nrhp_refs_all:
- '98001121'
name: Povey, John E. G., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1312 NE Tillamock St.
gers_id: 0b877c17-db6d-4777-bcd2-0ac57567450d
status: finished
publishable: true
held_reason: null
lon: -122.65211733846155
lat: 45.53728542307692
eave_height_m: 6.4
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001121.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001121.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001121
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
source_script: pipeline/manual/98001121.py
model_file: models/oregon/multnomah/models-by-gers/0b877c17-db6d-4777-bcd2-0ac57567450d.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.65211733846155
  lat: 45.53728542307692
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000076eff2bebba95ec0cf543ebac7c44640647ec921bda95ec0295888b3c7c44640709fb01fbda95ec0e24f9ec3c6c44640e773ee76bda95ec0b8d0f0c1c6c44640e157f66ebda95ec0ae484c50c3c446408e171c6fbca95ec096067e54c3c4464023d7f26fbca95ec0a2c8a4d0c3c4464064b213b9bba95ec0f5c6ffd3c3c44640b8b06ebcbba95ec00cd58338c5c44640b86b5386bba95ec0a1945a39c5c44640d6c9198abba95ec01d0c2bcbc6c44640b8b06ebcbba95ec0884c54cac6c4464076eff2bebba95ec0cf543ebac7c44640
  bbox:
  - -122.652189
  - 45.5372105
  - -122.6520706
  - 45.5373452
  index_anchor_offset_m: 1.23
---

# 98001121 — Povey, John E. G., House

1312 NE Tillamock St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `0b877c17-db6d-4777-bcd2-0ac57567450d`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/98001121.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**98001121 — Povey, John E. G., House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Queen Anne/Eastlake 2st 28x46ft shingle walls, steep gable, round art-glass window, ornate porch spindlework; photo gable front round window

Model: bespoke `pipeline/manual/98001121.py` rooted on the Overture footprint from
`conflation/oregon/final29-queue.json` (area 116 m2, GERS `0b877c17-db6d-4777-bcd2-0ac57567450d`).
Eave 6.4 m, total 10.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
added/emphasised documented feature(s) (gablet(b,FRONT,t=0.5,w=3.4,h0=6.2,h=10.6); chimney_at(b,b.cx-2,b.cy-3,11.4)). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/98001121.py`; packet `models/oregon/by-gers/0b877c17-db6d-4777-bcd2-0ac57567450d/model.gltf` +
`metadata.json` (94778 bytes, sha256 fc1a8c14ef94…).

### Independent review (tranche29, separate reviewer agent, did not sculpt)

Section 7 re-read and nomination photos (cache; embedded exterior photos in Text PDF for 11001064/100000499) + render2 viewed. Fix: azimuth to south front 3/4; round art-glass arch kept at scale. Regenerated bespoke script; render3: render3. Verdict: Publishable.
