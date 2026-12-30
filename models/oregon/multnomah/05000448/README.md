---
nrhp_ref: 05000448
nrhp_refs_all:
- 05000448
name: Anderson, Emanuel and Christina, House
state: oregon
county: Multnomah
county_slug: multnomah
city: Gresham
address: 1420 SE Roberts Ave.
gers_id: 6fc32f54-1c75-47bd-9f2b-daca98f412b6
status: finished
publishable: true
held_reason: null
lon: -122.41683862941176
lat: 45.48633804705882
eave_height_m: 4.6
total_height_m: 8.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/05000448.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/05000448.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/05000448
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
source_script: pipeline/manual/05000448.py
model_file: models/oregon/multnomah/models-by-gers/6fc32f54-1c75-47bd-9f2b-daca98f412b6.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.41683862941176
  lat: 45.48633804705882
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 010300000001000000110000009c89e942ac9a5ec010ae80423dbe4640c6089744ac9a5ec0d95a046b41be46401f680586ac9a5ec06d1adb6b41be46406645798bac9a5ec0defd96a542be46404e8a45c2ad9a5ec073bd6da642be4640c5eb55bfad9a5ec00292fafc41be4640711b0de0ad9a5ec0d8124dfb41be4640e97c1dddad9a5ec07924b95741be464042dc8b1eae9a5ec00ee48f5841be4640247ec51aae9a5ec0c1d6b67240be46407ddd335cae9a5ec056968d7340be4640bf9eaf59ae9a5ec0aadc9fe63fbe4640e3772ee7ad9a5ec03f9c76e73fbe46408f79d3e3ad9a5ec0753fa7203fbe46400cb2c0b2ad9a5ec09ebe54223fbe4640d7112cb3ad9a5ec0bdaf253f3dbe46409c89e942ac9a5ec010ae80423dbe4640
  bbox:
  - -122.4168921
  - 45.4862441
  - -122.416764
  - 45.486409
  index_anchor_offset_m: 0.97
---

# 05000448 — Anderson, Emanuel and Christina, House

1420 SE Roberts Ave., Gresham, Multnomah County, Oregon.

Status **finished**. GERS `6fc32f54-1c75-47bd-9f2b-daca98f412b6`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/05000448.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**05000448 — Anderson, Emanuel and Christina, House (Gresham)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1.5st Queen Anne asymmetrical 20x54ft, cross-gable composition roof, lapped siding, shingled gable ends king-post stickwork, cutaway bays, recessed upper porch; photo north front through trees

Model: bespoke `pipeline/manual/05000448.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 136 m2, GERS `6fc32f54-1c75-47bd-9f2b-daca98f412b6`).
Eave 4.6 m, total 8.4 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
cross-gable front not legible; front gablet and bay added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/05000448.py`; packet `models/oregon/by-gers/6fc32f54-1c75-47bd-9f2b-daca98f412b6/model.gltf` +
`metadata.json` (93997 bytes, sha256 744e2342c274…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/05000448-Text.pdf`), nomination photos viewed (`05000448-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: removed invented front porch (Sec7 recessed upper west porch); cutaway bay and cross-gable reduced to house scale, west shed dormer added. Regenerated bespoke script (no procedural generator), render3 saved: render3.
