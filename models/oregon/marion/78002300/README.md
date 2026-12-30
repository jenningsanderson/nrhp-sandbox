---
nrhp_ref: '78002300'
nrhp_refs_all:
- '78002300'
name: McCully, David, House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 1365 John St., S.
gers_id: 4c79588b-db17-408b-9415-2ae023e94e61
status: finished
publishable: true
held_reason: null
lon: -123.05033724
lat: 44.92779506
eave_height_m: 5.2
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002300.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002300.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002300
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/78002300.py
model_file: models/oregon/marion/models-by-gers/4c79588b-db17-408b-9415-2ae023e94e61.gltf
index: models/oregon/marion/index.yaml
anchor:
  lon: -123.05033724
  lat: 44.92779506
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000001f12bef737c35ec0ef37da71c3764640c54d57c139c35ec0f56adb8bc37646402aa09adc39c35ec003c9e0cdbf7646408464011338c35ec0fd95dfb3bf7646401f12bef737c35ec0ef37da71c3764640
  bbox:
  - -123.0504066
  - 44.9277253
  - -123.050291
  - 44.9278426
  index_anchor_offset_m: 1.53
---

# 78002300 — McCully, David, House

1365 John St., S., Salem, Marion County, Oregon.

Status **finished**. GERS `4c79588b-db17-408b-9415-2ae023e94e61`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002300.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002300 — McCully, David, House (Salem)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Carpenter Gothic cottage, gabled ends, central gable pointed-arch double doors to porch deck, pierced horseshoe posts, 9/1 and 4/4 windows; photo east elevation

Model: bespoke `pipeline/manual/78002300.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 109 m2, GERS `4c79588b-db17-408b-9415-2ae023e94e61`).
Eave 5.2 m, total 8.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
central gable/porch deck was underscaled; gablet and arched front enlarged. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/78002300.py`; packet `models/oregon/by-gers/4c79588b-db17-408b-9415-2ae023e94e61/model.gltf` +
`metadata.json` (93974 bytes, sha256 c99d0bd12151…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/78002300-Text.pdf`), nomination photos viewed (`78002300-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: wall colour to Sec7 Cape Hatteras blue/white trim; full-width porch slab narrowed to central porch+deck, oversize arched glass panel reduced to pointed-arch entry, north-end chimney added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
