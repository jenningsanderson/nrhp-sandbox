---
nrhp_ref: 05000827
nrhp_refs_all:
- 05000827
name: Malarkey, Herbert and Elizabeth, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 1717 SW Elm St.
gers_id: 7af3c74e-264d-41b5-8440-b8094e9f27e9
status: finished
publishable: true
held_reason: null
lon: -122.69618072
lat: 45.50957653333333
eave_height_m: 7.2
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000827.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000827.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000827
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/05000827.py
model_file: models/oregon/multnomah/models-by-gers/7af3c74e-264d-41b5-8440-b8094e9f27e9.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69618072
  lat: 45.50957653333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f000000755b7dd08eac5ec0ffa4ebd33bc1464093718c648fac5ec09ac5d5123cc14640b672e5a290ac5ec0c0f5173037c14640526e916a8eac5ec0e4ff441b36c1464088e013468eac5ec014984eeb36c146407d3b2e4f8cac5ec09dddb5df35c146408fd7cdd68bac5ec0a899a4e837c146402f2581bc8dac5ec0b9eaf0c638c146405e4df96b8dac5ec0c478cdab3ac1464094eaf1318eac5ec02f432d173bc1464028aac8328eac5ec0b82638503bc1464028c1d1448eac5ec017b9a7ab3bc146403a2cc36e8eac5ec0761d05e33bc14640bdf3d59f8eac5ec0db583fec3bc14640755b7dd08eac5ec0ffa4ebd33bc14640
  bbox:
  - -122.6963279
  - 45.5094566
  - -122.6960351
  - 45.5096458
  index_anchor_offset_m: 2.68
---

# 05000827 — Malarkey, Herbert and Elizabeth, House

1717 SW Elm St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `7af3c74e-264d-41b5-8440-b8094e9f27e9`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000827.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05000827 — Malarkey, Herbert and Elizabeth, House (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st Colonial Revival cedar-shingle, hipped roof hipped dormers, main facade NW, Doric portico fluted columns triglyph frieze, projecting bay above portico; photo front corner

Model: bespoke `pipeline/manual/05000827.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 257 m2, GERS `7af3c74e-264d-41b5-8440-b8094e9f27e9`).
Eave 7.2 m, total 10.6 m.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
render1: hip shallow, portico too low vs Doric portico photo; ridge+portico raised. Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/05000827.py`; packet `models/oregon/by-gers/7af3c74e-264d-41b5-8440-b8094e9f27e9/model.gltf` +
`metadata.json` (129232 bytes, sha256 a14d09aa5269…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.

Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: Doric portico was a slab and hipped dormers buried; tall columned portico, projecting bay above it and enlarged dormers added.

Regenerated from bespoke `pipeline/manual/05000827.py`; render3:
render3 (z-buffer preview). No
procedural/generator output. Unseen elevations remain undocumented
inference as noted above.
