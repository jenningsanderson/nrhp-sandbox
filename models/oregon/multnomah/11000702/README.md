---
nrhp_ref: '11000702'
nrhp_refs_all:
- '11000702'
name: Bowers, George W. and Hetty A., House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 114 NE. 22nd Ave.
gers_id: 05aa916c-c1bb-4823-a80d-d80b5e9b35ab
status: finished
publishable: true
held_reason: null
lon: -122.64327012307693
lat: 45.523899430769234
eave_height_m: 7.0
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/11000702.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/11000702.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/11000702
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
source_script: pipeline/manual/11000702.py
model_file: models/oregon/multnomah/models-by-gers/05aa916c-c1bb-4823-a80d-d80b5e9b35ab.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.64327012307693
  lat: 45.523899430769234
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000013471e882ca95ec022e758390fc3464013471e882ca95ec07c94b65d0dc3464096427b502ba95ec07c94b65d0dc34640bb1e96172aa95ec07c94b65d0dc34640afe6a5072aa95ec011548d5e0dc34640afe6a5072aa95ec0396ba63110c34640de0b827d2aa95ec0396ba63110c346403854e7ac2aa95ec0aa0ce36e10c34640147b681f2ba95ec0818d356d10c3464013d78c672ba95ec0396ba63110c3464049a297512ca95ec0396ba63110c346407e422c512ca95ec022e758390fc3464013471e882ca95ec022e758390fc34640
  bbox:
  - -122.643343
  - 45.5238454
  - -122.6431903
  - 45.523939
  index_anchor_offset_m: 2.85
---

# 11000702 — Bowers, George W. and Hetty A., House

114 NE. 22nd Ave., Portland, Multnomah County, Oregon.

Status **finished**. GERS `05aa916c-c1bb-4823-a80d-d80b5e9b35ab`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/11000702.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**11000702 — Bowers, George W. and Hetty A., House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Photos embedded in Text PDF (Photos PDF is stub).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1910 Classical Revival poured-concrete stucco foursquare 2st raised basement, porch+balcony SW quadrant both stories, colossal Ionic columns, bracketed dentil metal cornice, butterfly roof, double-hung/casement sash; embedded photos porch/balcony

Model: bespoke `pipeline/manual/11000702.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 114 m2, GERS `05aa916c-c1bb-4823-a80d-d80b5e9b35ab`).
Eave 7.0 m, total 8.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
balcony deck slab between porch tiers; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/11000702.py`; packet `models/oregon/by-gers/05aa916c-c1bb-4823-a80d-d80b5e9b35ab/model.gltf` +
`metadata.json` (94271 bytes, sha256 c68db7c19c3a…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/11000702-Text.pdf), embedded exterior photos in Text PDF viewed (Photos PDF is stub), render2 compared, render3 saved.
Largest discrepancy fix: porch/balcony narrowed to SW-quadrant documented extent, dark slabs lightened to stucco, balcony deck reduced. Regenerated bespoke script (no procedural generator), render3 saved: render3.
