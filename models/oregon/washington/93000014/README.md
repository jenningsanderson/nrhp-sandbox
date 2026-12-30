---
nrhp_ref: '93000014'
nrhp_refs_all:
- '93000014'
name: Shaver--Bilyeu House
state: oregon
county: Washington
county_slug: washington
city: Tigard
address: 16445 SW. 92nd Ave.
gers_id: 7f835ad3-cf34-4070-96c7-83e5a327936c
status: finished
publishable: true
held_reason: null
lon: -122.77201742857143
lat: 45.40091628571429
eave_height_m: 4.4
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/93000014.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/93000014.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/93000014
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview:
    recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/93000014.py
model_file: models/oregon/washington/models-by-gers/7f835ad3-cf34-4070-96c7-83e5a327936c.gltf
index: models/oregon/washington/index.yaml
anchor:
  lon: -122.77201742857143
  lat: 45.40091628571429
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000700000035351a0a69b15ec0c0a5ad5b4eb346405a2bda1c67b15ec0fa6f6fc850b3464060a05a3368b15ec05fa5715e52b34640b93077d267b15ec0ac2814d852b34640350708e668b15ec087a81d5954b34640f3f79c056bb15ec0a152808351b3464035351a0a69b15ec0c0a5ad5b4eb34640
  bbox:
  - -122.7721571
  - 45.4008288
  - -122.7719185
  - 45.4010116
  index_anchor_offset_m: 1.66
---

# 93000014 — Shaver--Bilyeu House

16445 SW. 92nd Ave., Tigard, Washington County, Oregon.

Status **finished**. GERS `7f835ad3-cf34-4070-96c7-83e5a327936c`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/93000014.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**93000014 — Shaver--Bilyeu House (Tigard)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination Section 7 text read and photos viewed before sculpting.

Evidence: Queen Anne Cottage 1906, 1.5st balloon frame moved/reoriented diagonal, hipped roof rectangular+gabled ell, gabled wall dormers east/north eave returns, 36x41ft, verandah wraps 3 sides, drop siding cornerboards, composition roof, 1/1 paired sash, NE cutaway entry. Photos NE/SE verandah+dormers white

Model: bespoke `pipeline/manual/93000014.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 191 m2, GERS `7f835ad3-cf34-4070-96c7-83e5a327936c`).
Eave 4.4 m, total 8.4 m, roof `hip_prism`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
fixed for render2: hip roof total raised and scaled 0.90 after flat render1.
Renders: render1,
render2.

Gaps: Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain; Render iteration in REVIEW.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/93000014.py`; packet `models/oregon/by-gers/7f835ad3-cf34-4070-96c7-83e5a327936c/model.gltf` +
`metadata.json` (58652 bytes, sha256 5ff8241a773d9203…).

### Independent review (tranche17, separate reviewer — did not sculpt)

Section 7 cache re-read, nomination photos (embedded figures for 15000615/10000801) and render2 viewed. Largest discrepancy fixed in `pipeline/manual/93000014.py`: verandah wrapping three sides was one slab and wall dormers floated as white boxes; added columned verandah runs and front gablet dormer. Regenerated; render3 viewed (render3). Verdict: Publishable.
