---
nrhp_ref: '03000420'
nrhp_refs_all:
- '03000420'
name: Rosenfeld, Walter, Estate
state: oregon
county: Clackamas
county_slug: clackamas
city: Oregon City
address: 15361 S. Clackamas River Dr.
gers_id: a44cccb8-30ad-4288-b0d1-8105364e38e8
status: finished
publishable: true
held_reason: null
lon: -122.5476406
lat: 45.3956076
eave_height_m: 6.4
total_height_m: 10.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/03000420.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/03000420.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/03000420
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
source_script: pipeline/manual/03000420.py
model_file: models/oregon/clackamas/models-by-gers/a44cccb8-30ad-4288-b0d1-8105364e38e8.gltf
index: models/oregon/clackamas/index.yaml
---

# 03000420 — Rosenfeld, Walter, Estate

15361 S. Clackamas River Dr., Oregon City, Clackamas County, Oregon.

Status **finished**. GERS `a44cccb8-30ad-4288-b0d1-8105364e38e8`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/03000420.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**03000420 — Rosenfeld, Walter, Estate (Oregon City)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: English Arts & Crafts Rosenfeld estate house, roof-dominated upper stories, stucco, cedar shake steep roof, massive uncoursed stone chimney flanking recessed entry, half-timber brick entry; photo front

Model: bespoke `pipeline/manual/03000420.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 208 m2, GERS `a44cccb8-30ad-4288-b0d1-8105364e38e8`).
Eave 6.4 m, total 10.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.
Complex/estate: only the matched building is modelled.

Iterations: render1 viewed against nomination photos/text; render2 after fix:
massive stone chimney absent; chimney, arch entry and gablet added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/03000420.py`; packet `models/oregon/by-gers/a44cccb8-30ad-4288-b0d1-8105364e38e8/model.gltf` +
`metadata.json` (190146 bytes, sha256 df22f11d7c10…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/03000420-Text.pdf`), nomination photos viewed (`03000420-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: massive stone chimney enlarged, recessed entry arch reduced, gable reduced, azimuth to front. Regenerated bespoke script (no procedural generator), render3 saved: render3.
