---
nrhp_ref: '73001574'
nrhp_refs_all:
- '73001574'
name: Marshfield Sun Printing Plant
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 1049 N. Front St.
gers_id: a9e91871-e853-4168-9e66-956ab98f9cdd
status: finished
publishable: true
held_reason: null
lon: -124.21218915000001
lat: 43.37458556666667
eave_height_m: 6.8
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/73001574.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/73001574.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/73001574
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
source_script: pipeline/manual/73001574.py
model_file: models/oregon/coos/models-by-gers/a9e91871-e853-4168-9e66-956ab98f9cdd.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.21218915000001
  lat: 43.37458556666667
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000060000005b4c22b1930d5fc07214c550f3af4540ead55b5e940d5fc0e8ce5d5cf4af45405a9f724c960d5fc00ddfc2baf1af454090cf752b950d5fc0973ecffaefaf4540d2db44d2930d5fc0c01369d1f1af45405b4c22b1930d5fc07214c550f3af4540
  bbox:
  - -124.2122985
  - 43.3745111
  - -124.2121394
  - 43.3746448
  index_anchor_offset_m: 1.17
---

# 73001574 — Marshfield Sun Printing Plant

1049 N. Front St., Coos Bay, Coos County, Oregon.

Status **finished**. GERS `a9e91871-e853-4168-9e66-956ab98f9cdd`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/73001574.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**73001574 — Marshfield Sun Printing Plant (Coos Bay)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2st plain frame Marshfield Sun 26x40ft truncated SE corner, drop siding, flat roof, 2-bay facade bracketed cornice, bay window off-center entry, full transom, brick flue; photo east front

Model: bespoke `pipeline/manual/73001574.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 100 m2, GERS `a9e91871-e853-4168-9e66-956ab98f9cdd`).
Eave 6.8 m, total 7.6 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
bay/transom storefront missing; bay, storefront and flue added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/73001574.py`; packet `models/oregon/by-gers/a9e91871-e853-4168-9e66-956ab98f9cdd/model.gltf` +
`metadata.json` (75127 bytes, sha256 c78b9768e036…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/73001574-Text.pdf`), nomination photos viewed (`73001574-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: bay lowered to ground-story bay, flue slimmed, floating awning removed, full-width transom, azimuth to east front. Regenerated bespoke script (no procedural generator), render3 saved: render3.
