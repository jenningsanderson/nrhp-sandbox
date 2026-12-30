---
nrhp_ref: '83002146'
nrhp_refs_all:
- '83002146'
name: Marshfield Elks Temple
state: oregon
county: Coos
county_slug: coos
city: Coos Bay
address: 195 S. 2nd St.
gers_id: a050078c-be02-4ee1-b45f-b1afd8a536a5
status: finished
publishable: true
held_reason: null
lon: -124.21441439999998
lat: 43.36746854
eave_height_m: 8.8
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/83002146.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/83002146.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/83002146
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
source_script: pipeline/manual/83002146.py
model_file: models/oregon/coos/models-by-gers/a050078c-be02-4ee1-b45f-b1afd8a536a5.gltf
index: models/oregon/coos/index.yaml
anchor:
  lon: -124.21441439999998
  lat: 43.36746854
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000a39aed65b60d5fc0ac32f8a00caf4540224a20cabc0d5fc03beddfab0caf454093a641d1bc0d5fc0d4b6611404af45404997a36cb60d5fc045fc790904af4540a39aed65b60d5fc0ac32f8a00caf4540
  bbox:
  - -124.2146495
  - 43.3673107
  - -124.2142577
  - 43.3675742
  index_anchor_offset_m: 4.29
---

# 83002146 — Marshfield Elks Temple

195 S. 2nd St., Coos Bay, Coos County, Oregon.

Status **finished**. GERS `a050078c-be02-4ee1-b45f-b1afd8a536a5`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/83002146.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**83002146 — Marshfield Elks Temple (Coos Bay)**

Verdict: Publishable (pending separate reviewer)

Source: NPS nomination Text + Photos PDFs (cache-first sequential fetch, `conflation/oregon/cache/83002146-Text.pdf`, `83002146-Photos.pdf`). Nomination Section 7 text read and photos viewed (pdf->images) before sculpting.

Evidence: Sec7: 1919-20 Elks Temple 2st 100x100ft, commercial ground stucco columns plate glass, brick upper arched casements fanlights, belt course cornice, round-arch west portal; photo arched upper/storefront

Model: bespoke `pipeline/manual/83002146.py` rooted on the Overture footprint from
`conflation/oregon/queue.json` (area 921 m2, GERS `a050078c-be02-4ee1-b45f-b1afd8a536a5`).
Eave 8.8 m, total 9.6 m, roof `flat`, floors/opening rows 2.
Features written in script: storefront, archwin, belt, arch.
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

Files: script `pipeline/manual/83002146.py`; packet `models/oregon/by-gers/a050078c-be02-4ee1-b45f-b1afd8a536a5/model.gltf` +
`metadata.json` (290818 bytes, sha256 9703a76e5573…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/83002146-Text.pdf`), nomination photos viewed (`83002146-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: ground floor read as small arched windows instead of plate-glass commercial fronts between stucco columns, round-arch west portal invisible; openings spacing widened for storefront bays, azimuth to west/south corner. Regenerated bespoke script (no procedural generator), render3 saved: render3 and viewed against nomination photo.
