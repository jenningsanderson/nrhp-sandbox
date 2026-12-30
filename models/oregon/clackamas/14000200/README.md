---
nrhp_ref: '14000200'
nrhp_refs_all:
- '14000200'
name: Oregon City Masonic Lodge
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 707 Main St.
gers_id: 78b50d53-7aa6-4db3-9002-7ce5ba77ab26
status: finished
publishable: true
held_reason: null
lon: -122.60828936666667
lat: 45.35819175
eave_height_m: 14.8
total_height_m: 17.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/14000200.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/14000200.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/14000200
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
source_script: pipeline/manual/14000200.py
model_file: models/oregon/clackamas/models-by-gers/78b50d53-7aa6-4db3-9002-7ce5ba77ab26.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.60828936666667
  lat: 45.35819175
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000006000000d2b2a492f0a65ec037aeda90daad4640619e3afbefa65ec0af88505bd9ad464033993b44eda65ec0a54e9bccd3ad4640599533cae9a65ec0fda19927d7ad46402d4f3118eda65ec08e01d9ebddad4640d2b2a492f0a65ec037aeda90daad4640
  bbox:
  - -122.6084334
  - 45.3580261
  - -122.6080194
  - 45.358335
  index_anchor_offset_m: 7.14
---

# 14000200 — Oregon City Masonic Lodge

707 Main St., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `78b50d53-7aa6-4db3-9002-7ce5ba77ab26`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/14000200.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**14000200 — Oregon City Masonic Lodge (Oregon City)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Photos embedded in Text PDF (Photos PDF is stub).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1907 Oregon City Masonic Lodge 4st reinforced concrete rectangular two-part commercial 3-bay Main facade, retail storefronts tiled bulkheads recessed entries, symmetrical upper fenestration, curvilinear parapet 1907/1846 lodge name/symbol, cast Greek-key quoins keystones; photo rear concrete block + front drawing

Model: bespoke `pipeline/manual/14000200.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 561 m2, GERS `78b50d53-7aa6-4db3-9002-7ce5ba77ab26`).
Eave 14.8 m, total 17.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
curvilinear central parapet crest; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/14000200.py`; packet `models/oregon/by-gers/78b50d53-7aa6-4db3-9002-7ce5ba77ab26/model.gltf` +
`metadata.json` (279738 bytes, sha256 509018fcf1e7…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/14000200-Text.pdf), embedded exterior photos in Text PDF viewed (Photos PDF is stub), render2 compared, render3 saved.
Largest discrepancy fix: retail storefronts and stone southern bay added, curvilinear parapet panel reduced. Regenerated bespoke script (no procedural generator), render3 saved: render3.
