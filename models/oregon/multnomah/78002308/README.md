---
nrhp_ref: '78002308'
nrhp_refs_all:
- '78002308'
name: Beth Israel School
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1230 SW Main St.
gers_id: 0bbc0403-34a0-4711-a695-c293edb5cdd5
status: finished
publishable: true
held_reason: null
lon: -122.68641192222223
lat: 45.517875
eave_height_m: 12.8
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002308.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002308.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002308
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: gabled facade projections multiplied/rescaled to photo,
    total corrected, azimuth to west front'
sculpt: sculpt.py
source_script: pipeline/manual/78002308.py
model_file: models/oregon/multnomah/models-by-gers/0bbc0403-34a0-4711-a695-c293edb5cdd5.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68641192222223
  lat: 45.517875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000da925511eeab5ec035796fb147c24640daacfa5cedab5ec0ed28ce5147c24640876c205decab5ec0279133034bc24640ce18e604edab5ec0c8e41e5c4bc24640abe6de68ecab5ec00886bd9a4dc246403ef669cbefab5ec0cb1f1d684fc24640de8838e7f1ab5ec0d542249e47c2464003b34291eeab5ec04d6551d845c24640da925511eeab5ec035796fb147c24640
  bbox:
  - -122.6866396
  - 45.5177565
  - -122.6863015
  - 45.5180483
  index_anchor_offset_m: 4.69
---

# 78002308 — Beth Israel School

1230 SW Main St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `0bbc0403-34a0-4711-a695-c293edb5cdd5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002308.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: gabled facade projections multiplied/rescaled to photo, total corrected, azimuth to west front

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002308 — Beth Israel School (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 3-story brick Beth Israel School 57x94ft, cast-stone bands, full-height arched west windows Romanesque arches, grouped upper windows, gabled projections, lightwell; photo N/W

Model: bespoke `pipeline/manual/78002308.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 530 m2, GERS `0bbc0403-34a0-4711-a695-c293edb5cdd5`).
Eave 12.8 m, total/ridge 13.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
gablet(b,FRONT,t=0.5,w=4.0,h0=12.4,h=14.6). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/78002308.py`; packet `models/oregon/by-gers/0bbc0403-34a0-4711-a695-c293edb5cdd5/model.gltf` +
`metadata.json` (408179 bytes, sha256 50c967fde2c6…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: gabled facade projections multiplied/rescaled to photo, total corrected, azimuth to west front.

Render3: render3. Verdict: publishable.
