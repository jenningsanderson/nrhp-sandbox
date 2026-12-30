---
nrhp_ref: '74001717'
nrhp_refs_all:
- '74001717'
name: Spring Valley Presbyterian Church
state: oregon
county: Polk
county_slug: polk
city: Zena
address: SE of McCoy
gers_id: e8294d35-dbf1-41ea-bec6-1a9176dd9c32
status: finished
publishable: true
held_reason: null
lon: -123.12849962
lat: 45.012746699999994
eave_height_m: 4.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001717.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001717.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001717
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: glass belvedere slab replaced by square louvered belfry
    inset from facade (photo), total to belfry cap, azimuth to east gable front'
sculpt: sculpt.py
source_script: pipeline/manual/74001717.py
model_file: models/oregon/polk/models-by-gers/e8294d35-dbf1-41ea-bec6-1a9176dd9c32.gltf
index: models/oregon/polk/index.yaml
anchor:
  lon: -123.12849962
  lat: 45.012746699999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000003d7084fb37c85ec047aaeffca28146408ed59c723bc85ec077007ad0a2814640653fe65e3bc85ec0cc0a45ba9f81464013dacde737c85ec09cb4bae69f8146403d7084fb37c85ec047aaeffca2814640
  bbox:
  - -123.1286284
  - 45.012687
  - -123.1284122
  - 45.0127865
  index_anchor_offset_m: 1.96
---

# 74001717 — Spring Valley Presbyterian Church

SE of McCoy, Zena, Polk County, Oregon.

Status **finished**. GERS `e8294d35-dbf1-41ea-bec6-1a9176dd9c32`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001717.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: glass belvedere slab replaced by square louvered belfry inset from facade (photo), total to belfry cap, azimuth to east gable front

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001717 — Spring Valley Presbyterian Church (Zena)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Vernacular Classic Revival church rectangular, gable roof central belfry inset from facade, hewn sills on stones, weatherboard, lancet side windows; photo NE

Model: bespoke `pipeline/manual/74001717.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 175 m2, GERS `e8294d35-dbf1-41ea-bec6-1a9176dd9c32`).
Eave 4.2 m, total/ridge 7.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
porch_cols(b,FRONT,width_frac=0.3,h=2.7,depth=1.4,ncols=2). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/74001717.py`; packet `models/oregon/by-gers/e8294d35-dbf1-41ea-bec6-1a9176dd9c32/model.gltf` +
`metadata.json` (94693 bytes, sha256 f1d73b62b7c6…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: glass belvedere slab replaced by square louvered belfry inset from facade (photo), total to belfry cap, azimuth to east gable front.

Render3: render3. Verdict: publishable.
