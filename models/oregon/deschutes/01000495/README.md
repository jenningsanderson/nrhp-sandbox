---
nrhp_ref: 01000495
nrhp_refs_all:
- 01000495
name: Hope--Van Allen House
state: oregon
county: Deschutes
county_slug: deschutes
city: Bend
address: 352 NW Drake Rd.
gers_id: 103c9158-65bb-4ea4-8a68-8805ae6430b3
status: finished
publishable: true
held_reason: null
lon: -121.3185042
lat: 44.0617918
eave_height_m: 4.6
total_height_m: 8.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/01000495.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/01000495.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/01000495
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
source_script: pipeline/manual/01000495.py
model_file: models/oregon/deschutes/models-by-gers/103c9158-65bb-4ea4-8a68-8805ae6430b3.gltf
index: models/oregon/deschutes/index.yaml
anchor:
  lon: -121.3185042
  lat: 44.0617918
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: cache:overture-oregon-buildings.json
  footprint_wkb_hex: 01030000000100000005000000af94658863545ec0418177f2e9074640af94658863545ec0a2f14410e7074640284701a260545ec0a2f14410e7074640284701a260545ec0418177f2e9074640af94658863545ec0418177f2e9074640
  bbox:
  - -121.318575
  - 44.061739
  - -121.318398
  - 44.061827
  index_anchor_offset_m: 1.72
---

# 01000495 — Hope--Van Allen House

352 NW Drake Rd., Bend, Deschutes County, Oregon.

Status **finished**. GERS `103c9158-65bb-4ea4-8a68-8805ae6430b3`. The county `index.yaml` is authoritative for NRHP ref → GERS, status, and held reason; this README is generated from it by `pipeline/migrate_layout.py`.

`sculpt.py` is the bespoke hand-built model script (migrated from `pipeline/manual/01000495.py`, paths patched repo-root-relative). Running it rebuilds the model packet/render at the legacy output paths named in the script; it does not update `index.yaml` or `models-by-gers/`.

## Judge / review summary

Review verdicts: Verdict: Publishable (pending separate reviewer) | Verdict: publishable

## Review notes

_From the review done while this model was sculpted. Some of the files it names aren't in this repository._

**01000495 — Hope--Van Allen House (Bend)**

Verdict: Publishable (pending separate reviewer)


Source: NPS nomination Text + Photos PDFs (cache-first, conflation/oregon/cache/).
Nomination Section 7 text read and photos viewed before sculpting.

Evidence: 1.5st English Cottage/Tudor-Craftsman Hope house 26.7x45.5ft, clapboard, steep roof, south entry vestibule round arch, south dining bay, chimney; photo main south facade

Model: bespoke `pipeline/manual/01000495.py` rooted on the Overture footprint from
`conflation/oregon/tranche25-queue.json` (area 139 m2, GERS `103c9158-65bb-4ea4-8a68-8805ae6430b3`).
Eave 4.6 m, total 8.0 m. Per-edge opening panels and feature geometry are
written literally in the script from the nomination description/photo evidence
above; no generic generator, no photo textures. Unseen elevations use the
documented bay rhythm and are undocumented inference.


Iterations: render1 viewed against nomination photos/text; render2 after fix:
arched entry/bay weak; arch, bay, chimney and dormer added. Renders: render1,
render2.

Gaps: fine ornament (brackets, cresting, signage lettering, patterned brick)
is represented by bands/blocks, not literal detail. Colours inferred where
nomination photos are B&W. Separate reviewer follows; render3/independent
review not done by sculptor.

Files: script `pipeline/manual/01000495.py`; packet `models/oregon/by-gers/103c9158-65bb-4ea4-8a68-8805ae6430b3/model.gltf` +
`metadata.json` (93471 bytes, sha256 9076c503bb2c…).

### Independent review (separate agent, did not sculpt)
Verdict: publishable
Source checked: nomination Section 7 text re-read (cache `conflation/oregon/cache/01000495-Text.pdf`), nomination photos viewed (`01000495-Photos.pdf`), render2 compared with photo/text.
Largest discrepancy fix: arched entry vestibule reduced, dining bay lowered, wide shed dormer, azimuth to south main facade, basalt chimney. Regenerated bespoke script (no procedural generator), render3 saved: render3.
