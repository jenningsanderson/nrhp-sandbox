---
nrhp_ref: '06000727'
nrhp_refs_all:
- '06000727'
name: Wilder Apartments
state: oregon
county: Lane
county_slug: lane
city: Eugene
address: 259 E. 13th Ave.
gers_id: 4c22d2b4-4626-44a4-9e32-24f8b83b50eb
status: finished
publishable: true
held_reason: null
lon: -123.08882312
lat: 44.045782759999994
eave_height_m: 10.0
total_height_m: 10.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/06000727.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/06000727.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/06000727
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: high
  provisional: false
  footprint_mismatch: null
  gaps_count: 2
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable
    after independent review. independentReview: recorded (separate agent)'
sculpt: sculpt.py
source_script: pipeline/manual/06000727.py
model_file: models/oregon/lane/models-by-gers/4c22d2b4-4626-44a4-9e32-24f8b83b50eb.gltf
index: models/oregon/lane/index.yaml
anchor:
  lon: -123.08882312
  lat: 44.045782759999994
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000001286014baec55ec0cf1841bedf054640ed478ac8b0c55ec0e75a0fbadf0546407ceb68c1b0c55ec06281afe8d6054640a129e043aec55ec04b3fe1ecd60546401286014baec55ec0cf1841bedf054640
  bbox:
  - -123.088915
  - 44.045621
  - -123.0887613
  - 44.0458906
  index_anchor_offset_m: 3.22
---

# 06000727 — Wilder Apartments

259 E. 13th Ave., Eugene, Lane County, Oregon.

Status **finished**. GERS `4c22d2b4-4626-44a4-9e32-24f8b83b50eb`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/06000727.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**06000727 — Wilder Apartments (Eugene)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/). Nomination text read and photos viewed before sculpting.

Evidence: Nomination: 3st red-brick apartments rectangular, south rounded-arch cream-brick entrance, cream stringcourses/lintels, steel casements, bracketed cornice truncated-hip parapet tile-look coping, flat roof; photos south+east, south+west

Model: bespoke `pipeline/manual/06000727.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 364 m2, GERS `4c22d2b4-4626-44a4-9e32-24f8b83b50eb`).
Eave 10.0 m, total 10.8 m, roof `flat`.
Per-edge opening panels and feature geometry are written literally in the script
from the nomination description/photo evidence above; no generic generator,
no photo textures. Unseen elevations use the documented bay rhythm and are
undocumented inference.

Iterations: render1 viewed against nomination photos/text; render2 after
per-building fixes (roof form/centering, feature placement, chimney/dormer
seating, band/porch proportions as applicable). Renders:
render1, render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Separate reviewer follows;
render3/independent review not done by sculptor.


Files: script `pipeline/manual/06000727.py`; packet `models/oregon/by-gers/4c22d2b4-4626-44a4-9e32-24f8b83b50eb/model.gltf` +
`metadata.json` (198352 bytes, sha256 fd92cb0ecbfdc051…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an inset slab at EAVE leaving a hollow parapet; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped to the actual footprint).

Regenerated from bespoke `pipeline/manual/06000727.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
