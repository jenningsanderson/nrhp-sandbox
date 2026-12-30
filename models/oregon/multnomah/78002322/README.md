---
nrhp_ref: '78002322'
nrhp_refs_all:
- '78002322'
name: Stratton-Cornelius House
state: oregon
county: Multnomah
county_slug: multnomah
city: Portland
address: 2182 SW Yamhill St.
gers_id: 9850d188-fc36-459e-92c5-cbaa5af031da
status: finished
publishable: true
held_reason: null
lon: -122.69636699
lat: 45.522374479999996
eave_height_m: 9.6
total_height_m: 13.2
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78002322.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78002322.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78002322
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
source_script: pipeline/manual/78002322.py
model_file: models/oregon/multnomah/models-by-gers/9850d188-fc36-459e-92c5-cbaa5af031da.gltf
index: models/oregon/multnomah/index.yaml
anchor:
  lon: -122.69636699
  lat: 45.522374479999996
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: conflation/oregon-multnomah/phase1.json
  footprint_wkb_hex: 01030000000100000014000000ceb4b39e90ac5ec0870a1f5be0c2464068171dda91ac5ec075cd3f55e0c246401519c2d691ac5ec0588cbad6dec246407920b24893ac5ec0b28f04d0dec24640f686b13b93ac5ec04ff6e0ffd8c24640a934bd1f92ac5ec038b41204d9c246409d13d62192ac5ec05b70500cdac2464092825d0391ac5ec0432e8210dac24640e580b80691ac5ec05437177fdbc24640bca5e6bc90ac5ec0e9f6ed7fdbc24640da03adc090ac5ec006668522ddc246408c7d6e0d91ac5ec071a6ae21ddc24640213d450e91ac5ec095aaa399ddc24640fd7d6bcc90ac5ec0be29519bddc24640923d42cd90ac5ec09406c8e1ddc24640e0089cb690ac5ec0b88086edddc24640c8afc4a890ac5ec0c4b876fdddc24640ceb4b39e90ac5ec023efc110dec246405137ab9990ac5ec07c201e2edec24640ceb4b39e90ac5ec0870a1f5be0c24640
  bbox:
  - -122.6964895
  - 45.5222473
  - -122.6963257
  - 45.5224718
  index_anchor_offset_m: 4.5
---

# 78002322 — Stratton-Cornelius House

2182 SW Yamhill St., Portland, Multnomah County, Oregon.

Status **finished**. GERS `9850d188-fc36-459e-92c5-cbaa5af031da`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/78002322.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**78002322 — Stratton-Cornelius House (Portland)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 3st Queen Anne cruciform 62x40ft, gable roof, brick basement, full-width 1st porch, elliptical 2nd balcony, projecting bays, eyebrow/dormer, 3 brick chimneys, shingle/clapboard; panorama photo

Model: bespoke `pipeline/manual/78002322.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 236 m2, GERS `9850d188-fc36-459e-92c5-cbaa5af031da`).
Eave 9.6 m, total 13.2 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
porch/balcony missing; porch, balcony, bay and chimney added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/78002322.py`; packet `models/oregon/by-gers/9850d188-fc36-459e-92c5-cbaa5af031da/model.gltf` +
`metadata.json` (198040 bytes, sha256 2ef1b1c8fc38…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/78002322-Text.pdf`), nomination photos viewed (`78002322-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: full-width facade porch extended across both south segments, chimney slimmed, eyebrow dormer. Regenerated bespoke script (no procedural generator), render3 saved: render3.
