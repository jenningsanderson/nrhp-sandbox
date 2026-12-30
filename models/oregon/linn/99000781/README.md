---
nrhp_ref: '99000781'
nrhp_refs_all:
- '99000781'
name: Macpherson, Hector and Margaret, Barn
state: oregon
county: Linn
county_slug: linn
city: Albany
address: 29780 Church Dr.
gers_id: d078374c-c4f7-44ab-9ef9-5eaab9d8a96e
status: finished
publishable: true
held_reason: null
lon: -123.19400064615385
lat: 44.51195101538462
eave_height_m: 4.2
total_height_m: 9.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000781.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000781.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000781
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: Gothic-arch end enlarged to photo profile (laminated
    rafters foundation-to-ridge), hayhood added, azimuth to north end; side shed in footprint retained'
sculpt: sculpt.py
source_script: pipeline/manual/99000781.py
model_file: models/oregon/linn/models-by-gers/d078374c-c4f7-44ab-9ef9-5eaab9d8a96e.gltf
index: models/oregon/linn/index.yaml
anchor:
  lon: -123.19400064615385
  lat: 44.51195101538462
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d000000b8e5232969cc5ec073b389dd88414640d09dbbb868cc5ec09bfeec478a4146407c687ae46acc5ec00c10bba58b414640f82702e66bcc5ec0baefbd648841464081c355af6ccc5ec084f068e388414640dada0c816dcc5ec0c1429c3d86414640bd546ccc6bcc5ec0a48b4d2b85414640642310af6bcc5ec0c25c4189854146404150c9946acc5ec080b56ad784414640a6d3ba0d6acc5ec0d3db9f8b86414640eecd6f9868cc5ec00951bea0854146402a8d98d967cc5ec0f01c250a88414640b8e5232969cc5ec073b389dd88414640
  bbox:
  - -123.1941836
  - 44.5118665
  - -123.1938385
  - 44.5120742
  index_anchor_offset_m: 2.04
---

# 99000781 — Macpherson, Hector and Margaret, Barn

29780 Church Dr., Albany, Linn County, Oregon.

Status **finished**. GERS `d078374c-c4f7-44ab-9ef9-5eaab9d8a96e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/99000781.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: Gothic-arch end enlarged to photo profile (laminated rafters foundation-to-ridge), hayhood added, azimuth to north end; side shed in footprint retained

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**99000781 — Macpherson, Hector and Margaret, Barn (Albany)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1924-25 end-opening 3-aisle dairy barn 34x110ft, Gothic laminated-rafter roof metal-clad, hayhood, 16 windows side elevations, open shed rear east; footprint area matches

Model: bespoke `pipeline/manual/99000781.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 341 m2, GERS `d078374c-c4f7-44ab-9ef9-5eaab9d8a96e`).
Eave 4.2 m, total/ridge 9.5 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
gablet(b,FRONT,t=0.5,w=2.4,h0=5.5,h=9.8). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/99000781.py`; packet `models/oregon/by-gers/d078374c-c4f7-44ab-9ef9-5eaab9d8a96e/model.gltf` +
`metadata.json` (84201 bytes, sha256 508f5aed44ac…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: Gothic-arch end enlarged to photo profile (laminated rafters foundation-to-ridge), hayhood added, azimuth to north end; side shed in footprint retained.

Render3: render3. Verdict: publishable.
