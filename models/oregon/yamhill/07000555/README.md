---
nrhp_ref: '07000555'
nrhp_refs_all:
- '07000555'
name: J.C. Penney Building
state: oregon
county: Yamhill
county_slug: yamhill
city: Newberg
address: 516 E. First St.
gers_id: d94377b8-dbd5-4610-a8eb-f70f637b3482
status: finished
publishable: true
held_reason: null
lon: -122.97416364
lat: 45.300086220000004
eave_height_m: 6.2
total_height_m: 7.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/07000555.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/07000555.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/07000555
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
source_script: pipeline/manual/07000555.py
model_file: models/oregon/yamhill/models-by-gers/d94377b8-dbd5-4610-a8eb-f70f637b3482.gltf
index: models/oregon/yamhill/index.yaml
anchor:
  lon: -122.97416364
  lat: 45.300086220000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000050000005646239f57be5ec04b68dce56ca646403136be405abe5ec01ce43fee6ca64640de4e6c4f5abe5ec03e7d5fb763a64640035fd1ad57be5ec06e01fcae63a646405646239f57be5ec04b68dce56ca64640
  bbox:
  - -122.9742621
  - 45.2999171
  - -122.974098
  - 45.3001993
  index_anchor_offset_m: 3.35
---

# 07000555 — J.C. Penney Building

516 E. First St., Newberg, Yamhill County, Oregon.

Status **finished**. GERS `d94377b8-dbd5-4610-a8eb-f70f637b3482`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/07000555.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**07000555 — J.C. Penney Building (Newberg)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1.5st Commercial J.C. Penney 40x104ft, brick facade cream belt courses, medallions, salmon cornice, large storefront, parapet sloping roof; photo north front

Model: bespoke `pipeline/manual/07000555.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 393 m2, GERS `d94377b8-dbd5-4610-a8eb-f70f637b3482`).
Eave 6.2 m, total 7.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
decorative belt courses missing; bands and storefront added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/07000555.py`; packet `models/oregon/by-gers/d94377b8-dbd5-4610-a8eb-f70f637b3482/model.gltf` +
`metadata.json` (133789 bytes, sha256 953557929ec1…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/07000555-Text.pdf`), nomination photos viewed (`07000555-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: azimuth to north facade, salmon cornice band, large storefront glazing, floating awning removed. Regenerated bespoke script (no procedural generator), render3 saved: render3.
