---
nrhp_ref: '84002940'
nrhp_refs_all:
- '84002940'
name: Astoria City Hall
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 1618 Exchange St.
gers_id: 1d0acf9d-6330-4d1d-938c-bc4ac98e57ba
status: finished
publishable: true
held_reason: null
lon: -123.8253964
lat: 46.188355
eave_height_m: 8.8
total_height_m: 11.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002940.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002940.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002940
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
source_script: pipeline/manual/84002940.py
model_file: models/oregon/clatsop/models-by-gers/1d0acf9d-6330-4d1d-938c-bc4ac98e57ba.gltf
index: models/oregon/clatsop/index.yaml
---

# 84002940 — Astoria City Hall

1618 Exchange St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `1d0acf9d-6330-4d1d-938c-bc4ac98e57ba`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002940.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84002940 — Astoria City Hall (Astoria)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st Colonial Revival Astoria City Hall 87x67ft, stone base, weatherboard, truncated hip roof barrel dormers, 5-bay west front corner pavilions pilasters, entablature parapet, columned porch; photo west front

Model: bespoke `pipeline/manual/84002940.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 597 m2, GERS `1d0acf9d-6330-4d1d-938c-bc4ac98e57ba`).
Eave 8.8 m, total 11.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
portico/entablature weak; columns, bands and dormer added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/84002940.py`; packet `models/oregon/by-gers/1d0acf9d-6330-4d1d-938c-bc4ac98e57ba/model.gltf` +
`metadata.json` (185683 bytes, sha256 d9c48e8b54fb…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/84002940-Text.pdf`), nomination photos viewed (`84002940-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: colossal porch columns reduced to entry porch + balcony, entablature/parapet band, barrel dormer enlarged. Regenerated bespoke script (no procedural generator), render3 saved: render3.
