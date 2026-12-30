---
nrhp_ref: '81000494'
nrhp_refs_all:
- '81000494'
name: West Side Feed and Sale Stable
state: oregon
county: Jackson
county_slug: jackson
city: Medford
address: 29 S. Grape St.
gers_id: a4268b6d-ef3a-4287-a7a2-972b172c4f41
status: finished
publishable: true
held_reason: null
lon: -122.87446464
lat: 42.32464266
eave_height_m: 8.4
total_height_m: 9.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/81000494.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/81000494.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/81000494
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
source_script: pipeline/manual/81000494.py
model_file: models/oregon/jackson/models-by-gers/a4268b6d-ef3a-4287-a7a2-972b172c4f41.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.87446464
  lat: 42.32464266
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000008d77ec0cf8b75ec0423d224b8b294540caccbba0f4b75ec05e30b8e68e294540a61eb3fdf5b75ec03e8166c6912945402708686cf9b75ec034cbaf308e2945408d77ec0cf8b75ec0423d224b8b294540
  bbox:
  - -122.8745986
  - 42.3245634
  - -122.8743059
  - 42.3247612
  index_anchor_offset_m: 2.44
---

# 81000494 — West Side Feed and Sale Stable

29 S. Grape St., Medford, Jackson County, Oregon.

Status **finished**. GERS `a4268b6d-ef3a-4287-a7a2-972b172c4f41`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/81000494.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**81000494 — West Side Feed and Sale Stable (Medford)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st commercial Italianate brick stable 40x70ft, southwest main facade, large arched wagon entry, segmental windows, corbelled cornice; historic photo front

Model: bespoke `pipeline/manual/81000494.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 252 m2, GERS `a4268b6d-ef3a-4287-a7a2-972b172c4f41`).
Eave 8.4 m, total 9.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
wagon arch missing; large arch front and cornice band added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/81000494.py`; packet `models/oregon/by-gers/a4268b6d-ef3a-4287-a7a2-972b172c4f41/model.gltf` +
`metadata.json` (105601 bytes, sha256 a549c12f1e87…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/81000494-Text.pdf`), nomination photos viewed (`81000494-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: floating awning removed, wagon arch reduced to ground-story opening, sign/cornice band on main facade. Regenerated bespoke script (no procedural generator), render3 saved: render3.
