---
nrhp_ref: '79002062'
nrhp_refs_all:
- '79002062'
name: Oak Grove Schoolhouse
state: oregon
county: Hood River
county_slug: hood_river
city: Hood River
address: SW of Hood River at 2121 Reed Rd.
gers_id: 1c726033-26cb-44aa-9226-38b7222d39f3
status: finished
publishable: true
held_reason: null
lon: -121.5864624
lat: 45.660728999999996
eave_height_m: 7.6
total_height_m: 15.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/79002062.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/79002062.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/79002062
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent) independentReview: bell-tower cupola raised to Sec7 50ft (15.2m total; cornice
    25ft eave retained), spurious chimney removed, cornice band added, azimuth to front'
sculpt: sculpt.py
source_script: pipeline/manual/79002062.py
model_file: models/oregon/hood_river/models-by-gers/1c726033-26cb-44aa-9226-38b7222d39f3.gltf
index: models/oregon/hood_river/index.yaml
anchor:
  lon: -121.5864624
  lat: 45.660728999999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000a33d5e4887655ec0fe277ff78ed4464050e3defc86655ec05307793d98d44640ef586c938a655ec0056a317898d4464042b3ebde8a655ec0b18a37328fd44640a33d5e4887655ec0fe277ff78ed44640
  bbox:
  - -121.586601
  - 45.660613
  - -121.586364
  - 45.660903
  index_anchor_offset_m: 3.57
---

# 79002062 — Oak Grove Schoolhouse

SW of Hood River at 2121 Reed Rd., Hood River, Hood River County, Oregon.

Status **finished**. GERS `1c726033-26cb-44aa-9226-38b7222d39f3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/79002062.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent) independentReview: bell-tower cupola raised to Sec7 50ft (15.2m total; cornice 25ft eave retained), spurious chimney removed, cornice band added, azimuth to front

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**79002062 — Oak Grove Schoolhouse (Hood River)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2-story school 50x100ft, hipped roof, cornice 25ft, bell-tower cupola 50ft, arched brick lintels, large window walls; photo side/front

Model: bespoke `pipeline/manual/79002062.py` rooted on the Overture footprint from
`conflation/oregon/final26-queue.json` (area 538 m2, GERS `1c726033-26cb-44aa-9226-38b7222d39f3`).
Eave 7.6 m, total/ridge 10.5 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
band2(b,3.6,4.0,'brick',0.14); chimney_at(b,b.cx-6,b.cy,11.2). Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/79002062.py`; packet `models/oregon/by-gers/1c726033-26cb-44aa-9226-38b7222d39f3/model.gltf` +
`metadata.json` (276091 bytes, sha256 620d054da318…).

### Independent review (tranche 26, separate reviewer — did not sculpt)

Section 7 re-read, nomination photos viewed (embedded in Text PDF where Photos PDF is placeholder), render2 compared. Fix: bell-tower cupola raised to Sec7 50ft (15.2m total; cornice 25ft eave retained), spurious chimney removed, cornice band added, azimuth to front.

Render3: render3. Verdict: publishable.
