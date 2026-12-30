---
nrhp_ref: '84000119'
nrhp_refs_all:
- '84000119'
name: Griffin, John N., House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 1643 Grand Ave.
gers_id: cd5384f5-074e-4ca0-b0f8-581b030e4dc2
status: finished
publishable: true
held_reason: null
lon: -123.82486994
lat: 46.18590673333333
eave_height_m: 5.4
total_height_m: 9.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84000119.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84000119.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84000119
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
source_script: pipeline/manual/84000119.py
model_file: models/oregon/clatsop/models-by-gers/cd5384f5-074e-4ca0-b0f8-581b030e4dc2.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.82486994
  lat: 46.18590673333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f00000086c77e16cbf45ec0580a37cfc717474069273916caf45ec0edf71ff4c7174740dab16c41caf45ec069554b3aca1747400a6a53d0c8f45ec00a7b246fca174740c3ff0c25c9f45ec06743a3e0ce1747400aacd2ccc9f45ec01f4f26c9ce17474063c625d8c9f45ec08442a962cf174740e5870096cbf45ec0e921bf23cf1747407414d67ccbf45ec0730b02d0cd174740399d64abcbf45ec0cc0e4cc9cd1747403f8b4a8fcbf45ec0448d9d4bcc1747408c118942cbf45ec0d3478556cc1747407aa69718cbf45ec0ce62731fca174740f751b241cbf45ec0bc259419ca17474086c77e16cbf45ec0580a37cfc7174740
  bbox:
  - -123.824931
  - 46.1857852
  - -123.8247567
  - 46.1860164
  index_anchor_offset_m: 3.31
---

# 84000119 — Griffin, John N., House

1643 Grand Ave., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `cd5384f5-074e-4ca0-b0f8-581b030e4dc2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84000119.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84000119 — Griffin, John N., House (Astoria)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1892 Queen Anne/Eastlake 1.5st rectangular shingled hipped roof gables N/W/E, projecting N gable slanted bay duplicated W, roof extension shelters porch to E bay, channel siding board-batten cornice shingled bays, Palladian gable windows brackets; photo N gable bay porch

Model: bespoke `pipeline/manual/84000119.py` rooted on the Overture footprint from
`conflation/oregon/final27-queue.json` (area 226 m2, GERS `cd5384f5-074e-4ca0-b0f8-581b030e4dc2`).
Eave 5.4 m, total 9.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
brick chimney through hip roof; also N/S render azimuth corrected where porch/front was hidden in render1.
Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/84000119.py`; packet `models/oregon/by-gers/cd5384f5-074e-4ca0-b0f8-581b030e4dc2/model.gltf` +
`metadata.json` (122428 bytes, sha256 109d5d191306…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 re-read (cache conflation/oregon/cache/84000119-Text.pdf), nomination photos viewed (conflation/oregon/cache/84000119-Photos.pdf), render2 compared, render3 saved.
Largest discrepancy fix: north bay glass slab narrowed and broken by storey band, porch narrowed. Regenerated bespoke script (no procedural generator), render3 saved: render3.
