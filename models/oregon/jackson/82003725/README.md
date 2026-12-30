---
nrhp_ref: '82003725'
nrhp_refs_all:
- '82003725'
name: Bursell, Victor and Bertha, House
state: oregon
county: Jackson
county_slug: jackson
city: Central Point
address: 3075 Hanley Rd.
gers_id: 1339f4e2-b9db-435c-9b80-58eff18eb588
status: finished
publishable: true
held_reason: null
lon: -122.93032291818182
lat: 42.36085667272727
eave_height_m: 6.6
total_height_m: 8.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/82003725.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/82003725.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/82003725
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
source_script: pipeline/manual/82003725.py
model_file: models/oregon/jackson/models-by-gers/1339f4e2-b9db-435c-9b80-58eff18eb588.gltf
index: models/oregon/jackson/index.yaml
anchor:
  lon: -122.93032291818182
  lat: 42.36085667272727
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b00000084bc1e4c8abb5ec00004070f2e2e45408b0ffd2488bb5ec0c5477a072e2e454085f3041d88bb5ec0865fa05a332e4540bf02e2bf8abb5ec0ec9ada63332e45401e2224c18abb5ec04b8fa67a322e4540122cb3ad8bbb5ec09f8d017e322e4540060bccaf8bbb5ec0d51cc5de302e45401ec3633f8bbb5ec0ab9d17dd302e4540dc01e8418bbb5ec0e22cdb3d2f2e45405a3d714a8abb5ec08f2e803a2f2e454084bc1e4c8abb5ec00004070f2e2e4540
  bbox:
  - -122.9304008
  - 42.3607797
  - -122.9301827
  - 42.3609433
  index_anchor_offset_m: 3.98
---

# 82003725 — Bursell, Victor and Bertha, House

3075 Hanley Rd., Central Point, Jackson County, Oregon.

Status **finished**. GERS `1339f4e2-b9db-435c-9b80-58eff18eb588`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/82003725.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**82003725 — Bursell, Victor and Bertha, House (Central Point)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st Prairie School Bursell house, wood frame, low hip roof wide eaves, east orientation, horizontal bands, grouped windows, porch; historic east elevation photo

Model: bespoke `pipeline/manual/82003725.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 268 m2, GERS `1339f4e2-b9db-435c-9b80-58eff18eb588`).
Eave 6.6 m, total 9.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
Prairie horizontality weak; wide porch, bands and bay added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/82003725.py`; packet `models/oregon/by-gers/1339f4e2-b9db-435c-9b80-58eff18eb588/model.gltf` +
`metadata.json` (129504 bytes, sha256 04f2177fa2c8…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/82003725-Text.pdf`), nomination photos viewed (`82003725-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: full-width porch slab narrowed to central entrance porch, polygonal bay raised to 2nd story, low hip ridge lowered, azimuth to east front. Regenerated bespoke script (no procedural generator), render3 saved: render3.
