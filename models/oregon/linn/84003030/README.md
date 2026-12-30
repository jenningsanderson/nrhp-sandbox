---
nrhp_ref: '84003030'
nrhp_refs_all:
- '84003030'
name: First Evangelical Church of Albany
state: oregon
county: Linn
county_slug: linn
city: Albany
address: 1120 SW 12 Ave.
gers_id: e4e3d484-f798-4355-b9be-ff5a98ec4fa1
status: finished
publishable: true
held_reason: null
lon: -123.1154803
lat: 44.627178900000004
eave_height_m: 5.0
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84003030.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84003030.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84003030
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: azimuth to north front (bullseye/Gothic openings; steeple
    removed 1908, none modelled), total to gable'
sculpt: sculpt.py
source_script: pipeline/manual/84003030.py
model_file: models/oregon/linn/models-by-gers/e4e3d484-f798-4355-b9be-ff5a98ec4fa1.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -123.1154803
  lat: 44.627178900000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000009000000fce3bd6a65c75ec0fde373dd4a504640799274cd64c75ec059130b7c45504640eb083b2064c75ec042ff4ea445504640d3af631264c75ec01efb592c455046404a14104963c75ec0ade3535b45504640626de75663c75ec0d0e748d3455046409e2c109862c75ec00cd2e7fe45504640ebddc43563c75ec0b0a250604b504640fce3bd6a65c75ec0fde373dd4a504640
  bbox:
  - -123.115565
  - 44.627111
  - -123.1153927
  - 44.6273003
  index_anchor_offset_m: 3.48
---

# 84003030 — First Evangelical Church of Albany

1120 SW 12 Ave., Albany, Linn County, Oregon.

Status **finished**. GERS `e4e3d484-f798-4355-b9be-ff5a98ec4fa1`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84003030.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: azimuth to north front (bullseye/Gothic openings; steeple removed 1908, none modelled), total to gable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84003030 — First Evangelical Church of Albany (Albany)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Rectangular steep-gable church shiplap, boxed raking cornice paneled cornerboards, 4/4 windows pedimented moldings, bullseye + Gothic arched front openings, steeple removed 1908; historic photo north front

Model: bespoke `pipeline/manual/84003030.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 206 m2, GERS `e4e3d484-f798-4355-b9be-ff5a98ec4fa1`).
Eave 5.0 m, total/ridge 9.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
gablet(b,FRONT,t=0.5,w=3.0,h0=4.8,h=9.4). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/84003030.py`; packet `models/oregon/by-gers/e4e3d484-f798-4355-b9be-ff5a98ec4fa1/model.gltf` +
`metadata.json` (92813 bytes, sha256 196ca0655e69…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: azimuth to north front (bullseye/Gothic openings; steeple removed 1908, none modelled), total to gable.

Render3: render3. Verdict: publishable.
