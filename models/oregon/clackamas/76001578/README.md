---
nrhp_ref: '76001578'
nrhp_refs_all:
- '76001578'
name: Baker, Horace, Log Cabin
state: oregon
county: Clackamas
county_slug: clackamas
city: Carver
address: S of Carver off OR 224
gers_id: aa404afc-9747-4726-b5a7-0bc12b634bd2
status: finished
publishable: true
held_reason: null
lon: -122.49662163999999
lat: 45.3900975
eave_height_m: 3.4
total_height_m: 6.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/76001578.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/76001578.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/76001578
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
source_script: pipeline/manual/76001578.py
model_file: models/oregon/clackamas/models-by-gers/aa404afc-9747-4726-b5a7-0bc12b634bd2.gltf
index: models/oregon/clackamas/index.yaml
anchor:
  lon: -122.49662163999999
  lat: 45.3900975
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000c37872f2c79f5ec086f3ba8fedb14640ffefe3c3c79f5ec00ee5fa2df0b146409938a8b3c99f5ec02683ed71f0b146405dc136e2c99f5ec09e91add3edb14640c37872f2c79f5ec086f3ba8fedb14640
  bbox:
  - -122.496697
  - 45.3900623
  - -122.4965677
  - 45.3901503
  index_anchor_offset_m: 1.28
---

# 76001578 — Baker, Horace, Log Cabin

S of Carver off OR 224, Carver, Clackamas County, Oregon.

Status **finished**. GERS `aa404afc-9747-4726-b5a7-0bc12b634bd2`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/76001578.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**76001578 — Baker, Horace, Log Cabin (Carver)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1.5st log cabin 20x30ft, square milled logs, cantilevered gable loft over south door and east stair/balcony, stone chimney, 12-light windows; photo front/side cantilever

Model: bespoke `pipeline/manual/76001578.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 83 m2, GERS `aa404afc-9747-4726-b5a7-0bc12b634bd2`).
Eave 3.4 m, total 6.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
cantilever loft/balcony absent; porch deck, balcony rail and stone chimney added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/76001578.py`; packet `models/oregon/by-gers/aa404afc-9747-4726-b5a7-0bc12b634bd2/model.gltf` +
`metadata.json` (58588 bytes, sha256 3a7c39f69d13…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/76001578-Text.pdf`), nomination photos viewed (`76001578-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: removed porch posts/balcony slab contradicting cantilevered loft; cantilevered loft/balcony volume + stone chimney instead. Regenerated bespoke script (no procedural generator), render3 saved: render3.
