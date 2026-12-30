---
nrhp_ref: '74001720'
nrhp_refs_all:
- '74001720'
name: St. Peter's Roman Catholic Church
state: oregon
county: Wasco
county_slug: wasco
city: The Dalles
address: 3rd and Lincoln Sts.
gers_id: 60938c99-d6c2-453c-8f6a-808d1645a083
status: finished
publishable: true
held_reason: null
lon: -121.1876277
lat: 45.6027578
eave_height_m: 9.0
total_height_m: 53.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/74001720.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/74001720.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/74001720
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: steeple moved from nave centre to tower protrusion at
    east end, totalM corrected to Sec7 176ft=53.6m (was 14.0), entry arch moved off long side to tower
    face, azimuth to NE side/tower'
sculpt: sculpt.py
source_script: pipeline/manual/74001720.py
model_file: models/oregon/wasco/models-by-gers/60938c99-d6c2-453c-8f6a-808d1645a083.gltf
index: models/oregon/wasco/index.yaml
---

# 74001720 — St. Peter's Roman Catholic Church

3rd and Lincoln Sts., The Dalles, Wasco County, Oregon.

Status **finished**. GERS `60938c99-d6c2-453c-8f6a-808d1645a083`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/74001720.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: steeple moved from nave centre to tower protrusion at east end, totalM corrected to Sec7 176ft=53.6m (was 14.0), entry arch moved off long side to tower face, azimuth to NE side/tower

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**74001720 — St. Peter's Roman Catholic Church (The Dalles)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Brick Gothic church 100x40ft, 4 side bays buttresses, lancet windows, louvered belfry steeple 176ft cross/weathervane; interior photo + text (exterior form from Sec7)

Model: bespoke `pipeline/manual/74001720.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 422 m2, GERS `60938c99-d6c2-453c-8f6a-808d1645a083`).
Eave 9.0 m, total/ridge 14.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
arch_front(b,FRONT,t=0.5,w=3.6,h0=0.2,h1=7.2). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/74001720.py`; packet `models/oregon/by-gers/60938c99-d6c2-453c-8f6a-808d1645a083/model.gltf` +
`metadata.json` (148859 bytes, sha256 1bc7739009de…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: steeple moved from nave centre to tower protrusion at east end, totalM corrected to Sec7 176ft=53.6m (was 14.0), entry arch moved off long side to tower face, azimuth to NE side/tower.

Render3: render3. Verdict: publishable.
