---
nrhp_ref: '84002949'
nrhp_refs_all:
- '84002949'
name: Astoria Wharf and Warehouse Company
state: oregon
county: Clatsop
county_slug: clatsop
city: Astoria
address: Water St. between 3rd & 4th Sts.
gers_id: fb7cfbdf-d82d-4335-b9e8-d908f6771d58
status: finished
publishable: true
held_reason: null
lon: -123.8389865
lat: 46.19146836
eave_height_m: 9.4
total_height_m: 10.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/84002949.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/84002949.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/84002949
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
source_script: pipeline/manual/84002949.py
model_file: models/oregon/clatsop/models-by-gers/fb7cfbdf-d82d-4335-b9e8-d908f6771d58.gltf
index: models/oregon/clatsop/index.yaml
anchor:
  lon: -123.8389865
  lat: 46.19146836
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000004c0ba881b0f55ec0f741f1be8518474068d02bf9b3f55ec027f49fda85184740bcfc9820b4f55ec00ea320787c184740a03715a9b0f55ec0def0715c7c1847404c0ba881b0f55ec0f741f1be85184740
  bbox:
  - -123.8391191
  - 46.1912952
  - -123.8388981
  - 46.1915849
  index_anchor_offset_m: 3.57
---

# 84002949 — Astoria Wharf and Warehouse Company

Water St. between 3rd & 4th Sts., Astoria, Clatsop County, Oregon.

Status **finished**. GERS `fb7cfbdf-d82d-4335-b9e8-d908f6771d58`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/84002949.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**84002949 — Astoria Wharf and Warehouse Company (Astoria)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/84002949-Text.pdf`, `84002949-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1892 warehouse 50x105ft 2 floors+basement masonry brick cemented, stone foundation, arched brick windows granite sills, tin cornice parapet flat roof; photo brick arched warehouse

Model: bespoke `pipeline/manual/84002949.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 520 m2, GERS `fb7cfbdf-d82d-4335-b9e8-d908f6771d58`).
Eave 9.4 m, total 10.2 m, roof `flat`, floors/opening rows 2.
Features written in script: archwin, belt, storefront.
No generic generator, no photo textures. Unseen elevations use the documented
bay rhythm and are undocumented inference.

Iterations: render1 viewed against nomination photos/text; largest discrepancy
was front-edge/render-azimuth choice hiding the principal facade features
(and, where applicable, roof/feature placement noted in script comments).
Render2 after fix: render azimuth corrected to principal front elevation,
feature placement corrected where render1 put it on a long side.
Renders: render1, render2.

Gaps: Secondary elevations/additions simplified to footprint walls + principal
roof mass; fine ornament (brackets, cresting, patterned shingles/brick,
signage) is represented by bands/blocks, not literal detail.
Separate reviewer follows; render3/independent review not done by sculptor.

Files: script `pipeline/manual/84002949.py`; packet `models/oregon/by-gers/fb7cfbdf-d82d-4335-b9e8-d908f6771d58/model.gltf` +
`metadata.json` (231507 bytes, sha256 e4161cecb715…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/84002949-Text.pdf`), nomination photos viewed (`84002949-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: warehouse ground floor read as shopfront doors; storefront openings corrected to arched warehouse windows, cornice band moved to parapet, azimuth to principal facade. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
