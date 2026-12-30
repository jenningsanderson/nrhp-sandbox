---
nrhp_ref: '13000805'
nrhp_refs_all:
- '13000805'
name: Green, Harry A. and Ada, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 3316 SE. Ankeny St.
gers_id: a632d8ab-11c2-4661-befa-81fe9eafea45
status: finished
publishable: true
held_reason: null
lon: -122.62923769411766
lat: 45.521809041176475
eave_height_m: 7.8
total_height_m: 11.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13000805.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13000805.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13000805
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
source_script: pipeline/manual/13000805.py
model_file: models/oregon/multnomah/models-by-gers/a632d8ab-11c2-4661-befa-81fe9eafea45.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.62923769411766
  lat: 45.521809041176475
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000011000000fca3141942a85ec0a3618ca3cdc2464031a0cd6042a85ec007df45a9cec2464036fba82b44a85ec0c6db4aafcdc24640cb411a5f45a85ec073f15c84cec2464023ccfe8a46a85ec0b500c864ccc246402e2cc94b48a85ec0f751b241cbc2464076374f7548a85ec0d553f53cc9c24640c949175149a85ec0b197b734c8c24640bd28305349a85ec0719af4adc5c24640f3cb608c48a85ec018df6124c5c24640c3bd8d2848a85ec0cacb50cbc5c246403403a61d48a85ec071dc73aac6c2464066683c1144a85ec0b7de2527c9c24640bfc7aa5244a85ec099abd50dcac246409829f74c40a85ec03e12e5c1ccc24640745078bf40a85ec073c34a60cec24640fca3141942a85ec0a3618ca3cdc24640
  bbox:
  - -122.6294754
  - 45.5216413
  - -122.6289246
  - 45.5219318
  index_anchor_offset_m: 5.38
---

# 13000805 — Green, Harry A. and Ada, House

3316 SE. Ankeny St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `a632d8ab-11c2-4661-befa-81fe9eafea45`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/13000805.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**13000805 — Green, Harry A. and Ada, House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Photos embedded in Text PDF (Photos PDF is stub).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1928 Spanish Colonial Revival/Eclectic 2st stucco red-tile roofs, attached semicircular bathhouse/pool + 3-car garage covered walkways single resource, towers curved walls cast relief elaborate surrounds iron/bronze entrance porch; photo stucco courtyard fountain blue windows tile roof

Model: bespoke `pipeline/manual/13000805.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 565 m2, GERS `a632d8ab-11c2-4661-befa-81fe9eafea45`).
Eave 7.8 m, total 11.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
second tile-capped tower from Sec7 towers plural; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/13000805.py`; packet `models/oregon/by-gers/a632d8ab-11c2-4661-befa-81fe9eafea45/model.gltf` +
`metadata.json` (222343 bytes, sha256 e9bc266fdc77…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/13000805-Text.pdf), embedded exterior photos in Text PDF viewed (Photos PDF is stub), render2 compared, render3 saved.
Largest discrepancy fix: azimuth/front corrected to primary north elevation (render2 showed south), towers moved to north entry cluster and raised above tile roof. Regenerated bespoke script (no procedural generator), render3 saved: render3.
