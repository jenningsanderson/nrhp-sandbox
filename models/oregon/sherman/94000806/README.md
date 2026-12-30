---
nrhp_ref: '94000806'
nrhp_refs_all:
- '94000806'
name: Moore, John and Helen, House
state: oregon
county: Sherman
county_slug: sherman
city: Moro
address: 66432 US 97
gers_id: 85db6e82-83d9-4c49-b79f-17bc213d0bfa
status: finished
publishable: true
held_reason: null
lon: -120.75453594285715
lat: 45.4456492
eave_height_m: 6.6
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/94000806.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/94000806.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/94000806
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: low
  provisional: true
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/94000806.py
model_file: models/oregon/sherman/models-by-gers/85db6e82-83d9-4c49-b79f-17bc213d0bfa.gltf
index: models/oregon/sherman/index.yaml
anchor:
  lon: -120.75453594285715
  lat: 45.4456492
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000007000000cf68ab9248305ec09a513de30cb94640922ae5104c305ec05990c1e50cb9464026eabb114c305ec001c7f9f609b94640cebbfb2d4b305ec001c7f9f609b94640cebbfb2d4b305ec0e399e15009b946402e88ed9348305ec04fda0a5009b94640cf68ab9248305ec09a513de30cb94640
  bbox:
  - -120.7546429
  - 45.4455967
  - -120.7544295
  - 45.4457061
  index_anchor_offset_m: 1.33
---

# 94000806 — Moore, John and Helen, House

66432 US 97, Moro, Sherman County, Oregon.

Status **finished**. GERS `85db6e82-83d9-4c49-b79f-17bc213d0bfa`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/94000806.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**94000806 — Moore, John and Helen, House (Moro)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/; embedded Text-PDF photos where Photos PDF not digitized).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1882 Moore Italianate 2-story+1-story east ell 55x27ft, shiplap, low-pitch hip bracketed eaves, double bay window west front tall 4/4 both stories, small hip entrance porch square posts; photos north front/west

Model: bespoke `pipeline/manual/94000806.py` rooted on the Overture footprint from
`conflation/oregon/final28-queue.json` (area 193 m2, GERS `85db6e82-83d9-4c49-b79f-17bc213d0bfa`).
Eave 6.6 m, total 8.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
double bay underscaled; enlarged bay. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/94000806.py`; packet `models/oregon/by-gers/85db6e82-83d9-4c49-b79f-17bc213d0bfa/model.gltf` +
`metadata.json` (106193 bytes, sha256 7e7420ac0560…).

### Independent review (separate reviewer, render3)

- Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/94000806-Text.pdf), nomination photos viewed (94000806-Photos.pdf), render2 compared, render3 saved.
- Largest discrepancy fixed: azimuth to north front; double bay moved to western side of front, porch narrowed/offset to east ell + entry porches.
- Status after review: publishable.
- Remaining gaps: unseen/secondary elevations inferred plain where nomination text/photos do not document them; colours inferred where photos are B&W; footprint-rooted massing retained except where demoted/held above.
