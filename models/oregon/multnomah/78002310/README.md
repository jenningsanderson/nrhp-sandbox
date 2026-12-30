---
nrhp_ref: '78002310'
nrhp_refs_all:
- '78002310'
name: Day Building
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2068 NW Flanders St.
gers_id: 3341d07f-0d99-4703-985a-678a41e36c29
status: finished
publishable: true
held_reason: null
lon: -122.69378723636363
lat: 45.52543837272727
eave_height_m: 10.5
total_height_m: 12.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002310.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002310.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002310
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/78002310.py
model_file: models/oregon/multnomah/models-by-gers/3341d07f-0d99-4703-985a-678a41e36c29.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69378723636363
  lat: 45.52543837272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b0000002a8afc9f68ac5ec049c8f61043c3464006f9348268ac5ec00b9524743cc3464043d83a8265ac5ec0a587fc8e3cc346404f102b9265ac5ec0c77f812040c346402bdb87bc65ac5ec009cb338a40c346404f5546c865ac5ec096ef744243c34640c03b9e3b66ac5ec043f1193f43c3464049da8d3e66ac5ec0efd819f043c346407de7172568ac5ec04ee152df43c346402ae9bc2168ac5ec03186281543c346402a8afc9f68ac5ec049c8f61043c34640
  bbox:
  - -122.6938858
  - 45.5252824
  - -122.6936956
  - 45.5255108
  index_anchor_offset_m: 4.18
---

# 78002310 — Day Building

2068 NW Flanders St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `3341d07f-0d99-4703-985a-678a41e36c29`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002310.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002310 — Day Building (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 3st+basement Colonial Revival Day apartments, north front, 3st Corinthian columns, balconies, pediment fan window, elaborate portico; photo front with Morgan buildings

Model: bespoke `pipeline/manual/78002310.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 339 m2, GERS `3341d07f-0d99-4703-985a-678a41e36c29`).
Eave 10.5 m, total 12.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
colossal portico absent; tall columns, pediment gablet and balcony added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/78002310.py`; packet `models/oregon/by-gers/3341d07f-0d99-4703-985a-678a41e36c29/model.gltf` +
`metadata.json` (186511 bytes, sha256 d29535f00f0c…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/78002310-Text.pdf`), nomination photos viewed (`78002310-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: azimuth to north front, colossal portico columns 6->4, pediment with fan window added above portico, balcony band. Regenerated bespoke script (no procedural generator), render3 saved: render3.
