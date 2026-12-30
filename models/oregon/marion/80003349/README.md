---
nrhp_ref: '80003349'
nrhp_refs_all:
- '80003349'
name: Burggraf-Burt-Webster House
state: oregon
county: Marion
county_slug: marion
city: Salem
address: 901 13th St., SE
gers_id: 2cf6c8c1-c0aa-4b4a-aacd-f6bff5e120ab
status: finished
publishable: true
held_reason: null
lon: -123.0296144
lat: 44.9285957
eave_height_m: 5.0
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/80003349.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/80003349.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/80003349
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
source_script: pipeline/manual/80003349.py
model_file: models/oregon/marion/models-by-gers/2cf6c8c1-c0aa-4b4a-aacd-f6bff5e120ab.gltf
index: models/oregon/marion/index.yaml
---

# 80003349 — Burggraf-Burt-Webster House

901 13th St., SE, Salem, Marion County, Oregon.

Status **finished**. GERS `2cf6c8c1-c0aa-4b4a-aacd-f6bff5e120ab`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/80003349.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**80003349 — Burggraf-Burt-Webster House (Salem)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1.5st Queen Anne cottage, east gable, north octagonal observatory tower, west hip, imbricated gable shingles, NE Eastlake porch, chimneys; historic photo

Model: bespoke `pipeline/manual/80003349.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 186 m2, GERS `2cf6c8c1-c0aa-4b4a-aacd-f6bff5e120ab`).
Eave 5.0 m, total 8.8 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
octagonal tower missing; turret, porch and gablet added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/80003349.py`; packet `models/oregon/by-gers/2cf6c8c1-c0aa-4b4a-aacd-f6bff5e120ab/model.gltf` +
`metadata.json` (134533 bytes, sha256 9f2b476c193e…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/80003349-Text.pdf`), nomination photos viewed (`80003349-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: octagonal observatory tower raised/steepened, NE porch narrowed, gable reduced, azimuth to front/tower. Regenerated bespoke script (no procedural generator), render3 saved: render3.
