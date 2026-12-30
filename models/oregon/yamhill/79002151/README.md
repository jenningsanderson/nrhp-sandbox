---
nrhp_ref: '79002151'
nrhp_refs_all:
- '79002151'
name: First Baptist Church
state: oregon
county: Yamhill
county_slug: yamhill
city: Dayton
address: 3rd and Main Sts.
gers_id: ec9c3723-8ded-4e92-a8bc-e42b5991381f
status: finished
publishable: true
held_reason: null
lon: -123.07668509999999
lat: 45.22159596
eave_height_m: 4.6
total_height_m: 13.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002151.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002151.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002151
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: steeple moved to front facade centre (photo), total corrected
    to steeple 13.8m (was 7.8), azimuth to south/east front'
sculpt: sculpt.py
source_script: pipeline/manual/79002151.py
model_file: models/oregon/yamhill/models-by-gers/ec9c3723-8ded-4e92-a8bc-e42b5991381f.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -123.07668509999999
  lat: 45.22159596
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000500000036c82423e7c45ec06c7649415c9c46408964236be8c45ec058135509609c464029b2d650eac45ec09a362dc25e9c4640d615d808e9c45ec0ae9921fa5a9c464036c82423e7c45ec06c7649415c9c4640
  bbox:
  - -123.0768015
  - 45.2215264
  - -123.0766075
  - 45.2216808
  index_anchor_offset_m: 1.74
---

# 79002151 — First Baptist Church

3rd and Main Sts., Dayton, Yamhill County, Oregon.

Status **finished**. GERS `ec9c3723-8ded-4e92-a8bc-e42b5991381f`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002151.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: steeple moved to front facade centre (photo), total corrected to steeple 13.8m (was 7.8), azimuth to south/east front

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002151 — First Baptist Church (Dayton)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Wood church with steeple + single-story annex 28x50ft shiplap gable, raised porch deck/stair, lancet windows; photo S/E steeple front

Model: bespoke `pipeline/manual/79002151.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 143 m2, GERS `ec9c3723-8ded-4e92-a8bc-e42b5991381f`).
Eave 4.6 m, total/ridge 7.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
porch_cols(b,FRONT,width_frac=0.4,h=2.7,depth=1.5,ncols=3). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/79002151.py`; packet `models/oregon/by-gers/ec9c3723-8ded-4e92-a8bc-e42b5991381f/model.gltf` +
`metadata.json` (88880 bytes, sha256 5e73ec558dc8…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: steeple moved to front facade centre (photo), total corrected to steeple 13.8m (was 7.8), azimuth to south/east front.

Render3: render3. Verdict: publishable.
