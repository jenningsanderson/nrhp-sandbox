---
nrhp_ref: '03000420'
nrhp_refs_all:
- '03000420'
name: Rosenfeld, Walter, Estate
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 15361 S. Clackamas River Dr.
gers_id: a44cccb8-30ad-4288-b0d1-8105364e38e8
status: finished
publishable: true
held_reason: null
lon: -122.54766336153845
lat: 45.39562359999999
eave_height_m: 6.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000420.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000420.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000420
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
source_script: pipeline/manual/03000420.py
model_file: models/oregon/clackamas/models-by-gers/a44cccb8-30ad-4288-b0d1-8105364e38e8.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.54766336153845
  lat: 45.39562359999999
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000d00000041518f230ca35ec03567d883a4b2464082dec0890da35ec0105dab98a5b24640ffa0e4c40da35ec0d5e8d500a5b24640c9e6aa790ea35ec05823168ca5b24640cfbaeb110fa35ec0d6a65604a4b24640c9cfa1670ea35ec08f28a380a3b24640c3f8c4950ea35ec000e48409a3b2464071033e3f0ca35ec03c4a253ca1b24640beb78e160ca35ec0e9d500a5a1b24640832cb06c0ba35ec036172422a1b2464042e4993c0aa35ec01191f52fa4b24640ca7c51cc0ba35ec07037d263a5b2464041518f230ca35ec03567d883a4b24640
  bbox:
  - -122.5477948
  - 45.3955424
  - -122.5474998
  - 45.3956786
  index_anchor_offset_m: 2.51
---

# 03000420 — Rosenfeld, Walter, Estate

15361 S. Clackamas River Dr., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `a44cccb8-30ad-4288-b0d1-8105364e38e8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03000420.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**03000420 — Rosenfeld, Walter, Estate (Oregon City)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: English Arts & Crafts Rosenfeld estate house, roof-dominated upper stories, stucco, cedar shake steep roof, massive uncoursed stone chimney flanking recessed entry, half-timber brick entry; photo front

Model: bespoke `pipeline/manual/03000420.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 208 m2, GERS `a44cccb8-30ad-4288-b0d1-8105364e38e8`).
Eave 6.4 m, total 10.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
Complex/estate: only the matched building is modelled.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
massive stone chimney absent; chimney, arch entry and gablet added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/03000420.py`; packet `models/oregon/by-gers/a44cccb8-30ad-4288-b0d1-8105364e38e8/model.gltf` +
`metadata.json` (190146 bytes, sha256 df22f11d7c10…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/03000420-Text.pdf`), nomination photos viewed (`03000420-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: massive stone chimney enlarged, recessed entry arch reduced, gable reduced, azimuth to front. Regenerated bespoke script (no procedural generator), render3 saved: render3.
