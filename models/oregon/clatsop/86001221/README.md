---
nrhp_ref: '86001221'
nrhp_refs_all:
- '86001221'
name: Foard, Martin, House
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: 690 Seventeenth St.
gers_id: 53e19497-967c-4d3c-b1e3-b91eeef496dc
status: finished
publishable: true
held_reason: null
lon: -123.8238022
lat: 46.186452433333336
eave_height_m: 6.4
total_height_m: 10.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86001221.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86001221.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86001221
quality:
  verdict: finished
  held_reason: null
  iterations: 3
  confidence: medium
  provisional: false
  footprint_mismatch: null
  gaps_count: 0
  judge_summary: 'Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable'
sculpt: sculpt.py
source_script: pipeline/manual/86001221.py
model_file: models/oregon/clatsop/models-by-gers/53e19497-967c-4d3c-b1e3-b91eeef496dc.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.8238022
  lat: 46.186452433333336
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 0103000000010000000f0000001e96bcf0b9f45ec0b261f2abde174740dc16c0efbaf45ec01d740987de1747405f82aed8baf45ec0008fa850dd17474065e3c116bbf45ec09b536e47dd17474029f922ebbaf45ec0f57695ffda1747401fe10f9ab8f45ec0ae0c4f54db1747406cda7ba7b8f45ec03075a103dc174740d8ef2ebcb7f45ec072642f25dc174740f564fed1b7f45ec0dc14ea44dd17474025d52df1b6f45ec0f484ca64dd17474031242713b7f45ec08e9f7c30df174740e9297288b8f45ec058baccfade17474096422097b8f45ec0b7d672c2df174740bf8d8301baf45ec0ab70708edf1747401e96bcf0b9f45ec0b261f2abde174740
  bbox:
  - -123.823919
  - 46.1863708
  - -123.8236659
  - 46.1865161
  index_anchor_offset_m: 1.26
---

# 86001221 — Foard, Martin, House

690 Seventeenth St., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `53e19497-967c-4d3c-b1e3-b91eeef496dc`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/86001221.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**86001221 — Foard, Martin, House (Astoria)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 2.5st Queen Anne balloon-frame, hipped roof with gabled projections N/W/S, slanted bays, varied siding, recessed west porch balcony, shingled belt course; photo west/south

Model: bespoke `pipeline/manual/86001221.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 214 m2, GERS `53e19497-967c-4d3c-b1e3-b91eeef496dc`).
Eave 7.0 m, total 11.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
west gable projection missing; gablet, bay and belt band added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/86001221.py`; packet `models/oregon/by-gers/53e19497-967c-4d3c-b1e3-b91eeef496dc/model.gltf` +
`metadata.json` (163344 bytes, sha256 83c813a2b331…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/86001221-Text.pdf`), nomination photos viewed (`86001221-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: eave lowered, recessed west porch arches added, shingled belt course band at porch level, gable projection reduced. Regenerated bespoke script (no procedural generator), render3 saved: render3.
