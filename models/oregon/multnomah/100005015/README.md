---
nrhp_ref: '100005015'
nrhp_refs_all:
- '100005015'
name: Wheeldon Annex
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 929-935 SW Salmon St.
gers_id: b793cade-c51e-40d3-9e1e-ec8e1a0f6561
status: finished
publishable: true
held_reason: null
lon: -122.68274305454544
lat: 45.51811088181818
eave_height_m: 20.2
total_height_m: 21.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100005015.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100005015.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100005015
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
source_script: pipeline/manual/100005015.py
model_file: models/oregon/multnomah/models-by-gers/b793cade-c51e-40d3-9e1e-ec8e1a0f6561.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.68274305454544
  lat: 45.51811088181818
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000b00000065564a2aaeab5ec07c9e3f6d54c246407a3b1d23b4ab5ec0c1864c9e57c246408cbd175fb4ab5ec0d9f62cbe57c24640eabc7ca1b6ab5ec0315b57714fc246400f5ab4a5b3ab5ec00ee7d0d84dc24640e63c635fb2ab5ec0dc508c8752c24640ab837291b1ab5ec0b247a81952c2464069609ad8b2ab5ec0fc1fbb664dc246405815866db0ab5ec0eb44381c4cc24640f9de3a5ab0ab5ec0c121af624cc2464065564a2aaeab5ec07c9e3f6d54c24640
  bbox:
  - -122.6830219
  - 45.5179477
  - -122.6825052
  - 45.5183027
  index_anchor_offset_m: 12.11
---

# 100005015 — Wheeldon Annex

929-935 SW Salmon St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `b793cade-c51e-40d3-9e1e-ec8e1a0f6561`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/100005015.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: Publishable after independent review. independentReview: recorded (separate agent)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**100005015 — Wheeldon Annex (Portland)**

Verdict: Publishable (pending separate reviewer)

Source: Substitute source (NPS not digitized), labeled in metadata materials. Nomination text read and photos viewed before sculpting.

Evidence: SUBSTITUTE Oregon SHPO nomination PDF (NPS Text/Photos not digitized): 5st+basement buff brick Italian Renaissance U-plan south entry court, rusticated ground banding, corbeled belt course, panelized frieze bracketed sheet-metal cornice, tripartite/paired multi-pane sash, arched courtyard entry; substitute photos south/west/courtyard viewed

Model: bespoke `pipeline/manual/100005015.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 885 m2, GERS `b793cade-c51e-40d3-9e1e-ec8e1a0f6561`).
Eave 20.2 m, total 21.6 m, roof `flat`.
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


Files: script `pipeline/manual/100005015.py`; packet `models/oregon/by-gers/b793cade-c51e-40d3-9e1e-ec8e1a0f6561/model.gltf` +
`metadata.json` (737216 bytes, sha256 e36ac18e2e4c5ee8…).


### Independent review (separate agent, did not sculpt) — render3

Verdict: Publishable after independent review.


Re-read Section 7 nomination text and viewed nomination photos/substitute
and render2 before fixing. Largest discrepancy / fix: flat roof was an inset slab at EAVE leaving the U-plan courtyard hollow; parapet walls now rise to TOTAL with the roof seated just below it (ear-clipped, not fanned across the courtyard). Substitute SHPO photos re-viewed.

Regenerated from bespoke `pipeline/manual/100005015.py`; render3:
render3 (z-buffer preview; render2's
painter-sort artifacts — far walls/openings painting over roofs — are not
model geometry). No procedural/generator output. Unseen elevations remain
undocumented inference as noted above.
