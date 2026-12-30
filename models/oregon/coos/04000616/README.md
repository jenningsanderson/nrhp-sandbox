---
nrhp_ref: '04000616'
nrhp_refs_all:
- '04000616'
name: Nerdrum--Conrad House
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 979 S. Fifth St.
gers_id: 6aedbd51-8261-43bf-87ae-98dd56d0025e
status: held
publishable: false
held_reason: Footprint 235m2 rectangle about 18.8x12.7m contradicts nomination 32x54ft plan (161m2, 9.8x16.5m);
  merges house with garage/carport/driveway mass, needs rematch/split
lon: -124.2179029
lat: 43.3584479
eave_height_m: 7.2
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/04000616.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/04000616.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/04000616
quality:
  verdict: held
  held_reason: Footprint 235m2 rectangle about 18.8x12.7m contradicts nomination 32x54ft plan (161m2,
    9.8x16.5m); merges house with garage/carport/driveway mass, needs rematch/split
  iterations: 3
  confidence: medium
  provisional: true
  footprint_mismatch: footprint-mismatch
  gaps_count: 3
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held (DEMOTED
    publishable->held by reviewer)'
sculpt: sculpt.py
source_script: pipeline/manual/04000616.py
model_file: models/oregon/coos/models-by-gers/6aedbd51-8261-43bf-87ae-98dd56d0025e.gltf
index: models/oregon/coos/index.yaml
---

# 04000616 — Nerdrum--Conrad House

979 S. Fifth St., Coos Bay, Coos County, Oregon.

Status **held** — held: Footprint 235m2 rectangle about 18.8x12.7m contradicts nomination 32x54ft plan (161m2, 9.8x16.5m); merges house with garage/carport/driveway mass, needs rematch/split. GERS `6aedbd51-8261-43bf-87ae-98dd56d0025e`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/04000616.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Footprint mismatch

footprint-mismatch

## Gaps

- Unseen elevations undocumented; bay rhythm from photo/text, secondary elevations inferred plain
- Render iteration in REVIEW
- Colours inferred where nomination photos are B&W

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: held (DEMOTED publishable->held by reviewer)

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**04000616 — Nerdrum--Conrad House (Coos Bay)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st Craftsman/American Foursquare stucco, flared hip roof, 3 hipped dormers, off-center east entry portico, oriel windows south, full-height brick chimney; historic photo front

Model: bespoke `pipeline/manual/04000616.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 235 m2, GERS `6aedbd51-8261-43bf-87ae-98dd56d0025e`).
Eave 7.2 m, total 10.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
dormers/oriels missing; dormers, bay and chimney added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/04000616.py`; packet `models/oregon/by-gers/6aedbd51-8261-43bf-87ae-98dd56d0025e/model.gltf` +
`metadata.json` (176156 bytes, sha256 461b88ff17d6…).

### Independent review (separate agent, did not sculpt)
Verdict: held (DEMOTED publishable->held by reviewer)
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/04000616-Text.pdf`), nomination photos viewed (`04000616-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: DEMOTED by reviewer; entry portico narrowed/off-center, bay removed, dormers enlarged, chimney to north elevation. Regenerated bespoke script (no procedural generator), render3 saved: render3.
Held reason (reviewer demotion): Footprint 235m2 rectangle about 18.8x12.7m contradicts nomination 32x54ft plan (161m2, 9.8x16.5m); merges house with garage/carport/driveway mass, needs rematch/split. Machine-readable held flag set in packet metadata.
